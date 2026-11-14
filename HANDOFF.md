# Handoff & Project Status (Updated Post-Audit & ML Model Comparison)

## 1. Project Status Overview
- **Phases 0 through 6**: 100% COMPLETE, INDEPENDENTLY AUDITED, & FULLY VERIFIED.
- **5-Model Distress Classifier Comparison Added**:
  - Implemented `backend/ml/train_distress_deep.py` benchmarking:
    1. **Logistic Regression** (Classical TF-IDF baseline)
    2. **Support Vector Machine (LinearSVC/RBF)**
    3. **Random Forest** (100 Balanced Estimators)
    4. **BiLSTM** (Bidirectional LSTM with learned embeddings)
    5. **1D CNN (TextCNN)** (Multi-scale convolution kernels [2, 3, 4] with adaptive max pooling)
  - Generated comparison artifacts:
    - [metrics.json](file:///d:/MINI%20PROJECT%2011/backend/ml/models/metrics.json) (Full metrics, per-class breakdown, confusion matrices, and train vs test overfitting check)
    - [comparison_table.md](file:///d:/MINI%20PROJECT%2011/backend/ml/models/comparison_table.md) (Clean Markdown table ready for PPT / report)
    - [comparison.png](file:///d:/MINI%20PROJECT%2011/backend/ml/models/comparison.png) (High-resolution 300 DPI bar chart)
    - Saved deep model checkpoints: `bilstm_distress.pt`, `textcnn_distress.pt`, and `deep_vocab.json`.
  - **Model Selection & Safety Retention**:
    - Primary selection metric: Recall on `severe` distress class.
    - Result: `LogisticRegression` achieved 1.000 severe recall and 1.000 macro F1 (with 0.986 5-fold CV severe recall). `BiLSTM` and `TextCNN` achieved 0.972 severe recall and 0.991 macro F1 (+0.009 train/test overfitting gap).
    - Production Decision: The deployed model remains `LogisticRegression` (`distress_model.joblib`) with zero CPU inference latency and rule-based fallback.

---

## 2. Verified Test Suite Metrics

| Pillar | Command | Results |
| :--- | :--- | :--- |
| **Backend Lint** | `cd backend; .\.venv\Scripts\ruff.exe check .` | **0 errors (clean)** |
| **Backend Types** | `cd backend; .\.venv\Scripts\mypy.exe app ml` | **0 errors in 50 source files** |
| **Backend Tests** | `cd backend; .\.venv\Scripts\pytest.exe -v` | **108 passed, 0 failed, 0 skipped** (82.12s) |
| **Frontend Lint** | `cd frontend; npm run lint` | **0 errors, 0 warnings** |
| **Frontend Types** | `cd frontend; npm run typecheck` | **0 errors** |
| **Frontend Tests** | `cd frontend; npm run test` | **31 passed across 11 files** |
| **Frontend Build** | `cd frontend; npm run build` | **Built in 8.47s (main chunk: 133.20 kB)** |
| **E2E Playwright** | `cd frontend; node test_all_viewports.cjs` | **4/4 viewports passed** (360px, 768px, 1280px, 1920px) |

---

## 3. How to Run (Windows / PowerShell)

### Prerequisites
- Python 3.15.2 (using `backend\.venv`) with PyTorch CPU (`torch-2.15.0+cpu`) and Matplotlib installed.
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
   - Health Check: [http://localhost:8000/health](http://localhost:8000/health) (`distress_mode: trained-model (sklearn)`)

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
   - `.env`, `.venv`, `node_modules`, `*.db`, `*.joblib`, `*.pt`, and font files are excluded/gitignored.

---

## 5. What Remains for the Student / User Before Presentation
1. **Update Slide Deck (PPT)**:
   - Insert the 5-model comparison table from [comparison_table.md](file:///d:/MINI%20PROJECT%2011/backend/ml/models/comparison_table.md) into your presentation slides.
   - Insert the visual chart from [comparison.png](file:///d:/MINI%20PROJECT%2011/backend/ml/models/comparison.png).
   - Use the UI screenshots in `frontend/screenshots/e2e_flow/` for product demo slides.
2. **Re-check Helplines Live**:
   - Before presenting to reviewers, manually call or verify the official helpline phone numbers.
3. **Native Speaker Clinical Review (Known Limitation)**:
   - State clearly during academic defense that clinical translations carry `"needs_native_review": true` pending clinical validation by certified psychiatrists before deployment in university wellness centers.
