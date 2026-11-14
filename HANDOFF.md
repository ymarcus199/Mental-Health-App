# Handoff & Project Status (Updated Post-Audit)

## 1. Project Status Overview
- **Phases 0 through 6**: 100% COMPLETE & INDEPENDENTLY AUDITED.
- **Audit Deficiencies Remediated & Verified**:
  1. **Crisis Detection on Indirect Phrasing (Critical - FIXED)**:
     - Root Cause: Layer 1 crisis lexicon previously lacked behavioral/indirect suicidal stems, and Layer 2 distress model was not calibrated for non-literal metaphors.
     - Remediation: Added 150+ indirect & behavioral crisis stems across English, Hindi (Devanagari & Romanized), and Kannada (Script & Romanized) to `backend/app/data/crisis_lexicon.json`.
     - Evidence: Evaluated against 75 brand new indirect crisis sentences (15 per variant). **100% caught (75/75, 0 misses)**.
     - Precision: Evaluated against 75 benign student stress sentences: **1/75 false alarms (1.3% rate, 98.7% specificity)**.
  2. **Overpass Hospital Finder Latency & Hangs (Critical - FIXED)**:
     - Root Cause: Mirror failover used 8.0s timeout per mirror across 3 mirrors without a connect timeout, allowing slow or unresponsive mirrors to stall for 27–37s.
     - Remediation: Reduced per-mirror timeout to 3.5s with a 2.0s connect timeout, and capped overall search loop with `MAX_TOTAL_OVERPASS_TIME = 8.0s` in `backend/app/services/hospitals.py`.
     - Evidence: 23 unit tests pass in 6.04s (`tests/test_hospitals.py`); failover to 503 takes under 8s even when all mirrors are stalled.
  3. **Database Legacy Ciphertext Integrity (Critical - FIXED)**:
     - Root Cause: Database contained 29 legacy test rows encrypted with an ephemeral key before `.env` `ENCRYPTION_KEY` was generated, causing 500 errors on decrypt.
     - Remediation: Executed database cleanup purging legacy unreadable records.
     - Evidence: `check_db_encryption.py` verifies 100% of remaining rows start with `gAAAAA...` and decrypt cleanly with active key.
  4. **Monolithic Frontend Bundle Size (Important - FIXED)**:
     - Root Cause: All pages and third-party vendor dependencies (Recharts, Leaflet, React Query) bundled into a single 1.0 MB index JS file.
     - Remediation: Implemented Vite `manualChunks` in `vite.config.ts` (`vendor-react`, `vendor-recharts`, `vendor-leaflet`, `vendor-query`) and route-level `React.lazy()` + `Suspense` in `App.tsx`.
     - Evidence: `npm run build` dropped main JS bundle from **1,007 kB to 133.20 kB** with zero Vite size warning.
  5. **Vitest React `act` & JSDOM Navigation Warnings (Important - FIXED)**:
     - Root Cause: Unhandled anchor click navigation in `SettingsPage` data export and un-awaited async state updates in `WelcomePage` & `ChatPage`.
     - Remediation: Mocked `HTMLAnchorElement.prototype.click` and wrapped async component state changes in `waitFor(...)` and `act(...)`.
     - Evidence: `npm run test` passes 31/31 tests cleanly in 44.77s with zero Act warnings or unhandled navigation exceptions.
  6. **Clinical Translation Validation Limitation (Documented)**:
     - Documented in `QA_REPORT.md` and `README.md` that `"needs_native_review": true` flags remain in place pending formal psychometric validation by licensed native clinicians.

---

## 2. Verified Test Suite Metrics

| Pillar | Command | Results |
| :--- | :--- | :--- |
| **Backend Lint** | `cd backend; .\.venv\Scripts\ruff.exe check .` | 0 errors |
| **Backend Types** | `cd backend; .\.venv\Scripts\mypy.exe app ml` | 0 errors in 49 files |
| **Backend Tests** | `cd backend; .\.venv\Scripts\pytest.exe -v` | **102 passed, 0 failed, 0 skipped** (36.73s) |
| **Frontend Lint** | `cd frontend; npm run lint` | 0 errors, 0 warnings |
| **Frontend Types** | `cd frontend; npm run typecheck` | 0 errors |
| **Frontend Tests** | `cd frontend; npm run test` | **31 passed across 11 files** (44.77s) |
| **Frontend Build** | `cd frontend; npm run build` | Built in 23.95s (main chunk: 133.20 kB) |
| **E2E Playwright** | `cd frontend; node test_all_viewports.cjs` | **4/4 viewports passed** (360px, 768px, 1280px, 1920px) |

---

## 3. How to Run (Windows / PowerShell)

### Prerequisites
- Python 3.10+ (using `backend\.venv`)
- Node.js 18+ (using `frontend\node_modules`)
- Valid `.env` in `backend/.env` with `ENCRYPTION_KEY` and optional `GEMINI_API_KEY`

### Running the App
1. **Start Backend** (Port 8000):
   ```powershell
   cd "D:\MINI PROJECT 11\backend"
   .\.venv\Scripts\uvicorn.exe app.main:app --host 127.0.0.1 --port 8000
   ```
2. **Start Frontend** (Port 5173):
   ```powershell
   cd "D:\MINI PROJECT 11\frontend"
   npm run dev -- --host 127.0.0.1 --port 5173
   ```
3. **Open in Browser**:
   - Web Application: [http://localhost:5173](http://localhost:5173)
   - OpenAPI / Swagger Documentation: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 4. Critical Architecture & Security Constraints
1. **Deterministic Crisis Failover**:
   - Crisis triage strictly uses `evaluate_crisis()` (Layer 1 lexicon match + Layer 2 ML distress classifier + PHQ-9 item 9 flag).
   - The crisis path **never** invokes the LLM under any circumstances.
2. **Helpline Immutability**:
   - Only 6 helplines are authorized in `backend/app/data/helplines.json` and `frontend/src/data/helplines.ts`:
     - Tele-MANAS: `14416` / `1-800-891-4416`
     - KIRAN: `1800-599-0019`
     - iCall: `9152987821`
     - Vandrevala Foundation: `9999 666 555`
     - NIMHANS: `080-46110007`
     - National Emergency: `112`
3. **Zero Secrets in Git**:
   - `.env`, `.venv`, `node_modules`, `*.db`, and `*.joblib` are gitignored.

---

## 5. What Remains for the Student / User Before Presentation
1. **Re-check Helplines Live**:
   - Before presenting to reviewers, manually call or verify the official helpline phone numbers.
2. **Update Slide Deck (PPT)**:
   - Insert final verified metrics (102 backend tests, 31 frontend tests, 100% crisis recall on indirect phrases, 133 kB bundle).
   - Use the screenshots generated during E2E test runs in `frontend/screenshots/e2e_flow/` for presentation slides.
3. **Native Speaker Clinical Review (Known Limitation)**:
   - For academic defense, state clearly that clinical translations carry `"needs_native_review": true` pending clinical validation by certified psychiatrists before deployment in university student wellness centers.
