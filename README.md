# Mann Saathi (मन साथी / ಮನ್ ಸಾಥಿ)

**Multilingual AI-Powered Mental Health Support Companion for College Students**  
*Languages supported: English, Hindi (हिन्दी / Hinglish), Kannada (ಕನ್ನಡ / Kanglish)*

---

## 1. Project Overview & Clinical Safety Principles

Mann Saathi is an empathetic, student-first mental health companion designed to reduce psychological distress, foster emotional awareness, and connect students to verified professional care.

### Hard Safety Constraints
1. **Supportive, Not Diagnostic**: The application **never** diagnoses clinical disorders (e.g. it never says "you have depression"), **never** recommends prescription medications or dosages, and **never** describes methods of self-harm.
2. **Deterministic Crisis Path**: Crisis detection runs **BEFORE** any LLM call. If suicidal intent or severe self-harm ideation is detected, the companion immediately returns a pre-written, localized compassionate response along with verified 24/7 helpline cards and nearby hospital options. **The LLM is strictly bypassed on the crisis path.**
3. **Field-Level Encryption at Rest**: All private user data (chat messages, journal thoughts, and mood notes) are encrypted using AES-128-CBC / HMAC-SHA256 (Fernet) before writing to the database.
4. **Zero-Trace Location & Search Privacy**:
   - **No Coordinates or Queries in Database**: User geographic coordinates (`lat`, `lon`) and geocoding search strings (`q`) are **never persisted** to the database or stored in user profiles.
   - **No Coordinates or Queries in Logs**: Application loggers are strictly audited to record only HTTP status codes, execution durations, and result counts. Exact coordinates and location query text are **never written to log files or telemetry**.
   - **Transient In-Memory Caching Only**: Nearby hospital queries are cached transiently in-memory for 10 minutes (keyed by coordinates rounded to 2 decimal places to prevent exact user tracing) with a 500-entry LRU cap. Geocode results are cached for 24 hours.
5. **Data Ownership & Deletion**: Users have full sovereignty over their data. Any user can export their complete decrypted data via `GET /api/me/export`, delete all activity via `DELETE /api/me/data`, or permanently destroy their account and all associated records via `DELETE /api/me`.

---

## 2. Helpline Verification & Deployment Notice

> [!IMPORTANT]
> **Helpline Numbers & Verification Date**  
> All crisis helplines in `backend/app/data/helplines.json` were strictly verified as of **November 10, 2026** (`last_verified: "2026-11-10"`).  
> Before any live production deployment, all telephone numbers, toll-free operational hours, and language routing **must be re-verified with the respective government bodies and institutions**:
> 
> - **Tele-MANAS** (Ministry of Health & Family Welfare, Govt. of India): `14416` (24/7, Toll-Free, 20+ Languages)
> - **KIRAN** (Ministry of Social Justice & Empowerment, Govt. of India): `1800-599-0019` (24/7, Toll-Free, 13 Languages)
> - **iCall** (Tata Institute of Social Sciences): `9152987821` (Mon–Sat daytime)
> - **Vandrevala Foundation**: `9999 666 555` (24/7, Multi-language)
> - **NIMHANS Helpline** (Bengaluru): `080-46110007` (24/7)
> - **National Emergency**: `112` (Police, Ambulance, Fire)
> 
> *No additional or unverified numbers are permitted in the application codebase.*

---

## 3. Translation Notice & Native Review Flag

> [!NOTE]
> **Native-Speaker Clinical Review**  
> All screening questionnaires (`screening_phq9_hi.json`, `screening_phq9_kn.json`, `screening_gad7_hi.json`, `screening_gad7_kn.json`) and self-care resource guides in Hindi and Kannada are marked with:  
> ```json
> "needs_native_review": true
> ```  
> While translated using compassionate, natural student-appropriate phrasing, **all non-English assessment instruments must undergo clinical validation by native-speaking mental health practitioners** prior to institutional university deployment.

---

## 4. Architecture & Technology Stack

- **Backend**: FastAPI (Python 3.11+), SQLAlchemy 2.0 (Async), aiosqlite / SQLite (dev) switchable to PostgreSQL, Pydantic v2, SlowAPI rate limiting, Fernet encryption (`cryptography`).
- **AI / LLM**: Pluggable `LLMProvider` interface with official Google GenAI SDK (`google-genai`). Automatic fallback to localized template bank on network timeout (>10s) or missing `GEMINI_API_KEY`.
- **Safety & ML**:
  - 3-Layer deterministic crisis detector (Layer 1: Multilingual lexicon with 240+ phrases; Layer 2: Severe distress probability ≥ 0.60; Layer 3: Skippable LLM JSON validator).
  - Anti-repetition engine combining token-set Jaccard similarity and SequenceMatcher ratios over previous conversation turns.
  - scikit-learn ML pipelines (`ml/train_distress.py`, `ml/train_emotion.py`) trained on synthetic student seed datasets (`ml/data/seed_distress.csv`).
  - Heavy transformer models (`ai4bharat/IndicBERTv2-MLM-only` ~500 MB; `google/muril-base-cased` ~950 MB) are loaded lazily; automated unit tests run in zero-download rule-based mode.

---

## 5. Setup & Running Instructions (Windows PowerShell)

### Prerequisites
- Python 3.11+
- Node.js 18+ (for frontend)
- Git

### 1. Backend Setup
```powershell
# From the repository root:
.\backend\setup.ps1
```

### 2. Configure Environment Variables
Create `backend/.env` based on `backend/.env.example`:
```ini
ENVIRONMENT=development
DATABASE_URL=sqlite+aiosqlite:///./mann_saathi.db
JWT_SECRET=your-secure-jwt-secret-at-least-32-characters
ENCRYPTION_KEY=your-fernet-base64-key
GEMINI_API_KEY=your-optional-gemini-key
GEMINI_MODEL=gemini-2.5-flash
```

### 3. Run Backend Server
```powershell
.\backend\run.ps1
```
The backend starts at `http://localhost:8000`.  
API documentation is available at `http://localhost:8000/docs` and diagnostics at `http://localhost:8000/health`.

### 4. Run Automated Test Suite
```powershell
.\backend\test.ps1
# Or directly via venv:
& ".\backend\.venv\Scripts\pytest.exe" backend/tests -v
```

---

## 6. Phase Roadmap
- **Phase 0**: Architectural Plan, Risk Matrix, Task List (Accepted)
- **Phase 1**: Backend Foundation, Auth, Encryption, Rate Limiting, Routers (Completed & Verified)
- **Phase 2**: Safety Engine, Crisis Lexicon, Distress/Emotion ML, Companion Orchestrator (Completed & Verified)
- **Phase 3**: Data Content, PHQ-9/GAD-7 Multilingual, 16 Resource Guides, Helplines (Completed & Verified)
- **Phase 4**: Hospital Proximity Finder with OpenStreetMap Overpass & Nominatim Geocoding (Completed & Verified)
- **Phase 5**: Mobile-First Accessible Frontend in React 18 + Vite + Tailwind CSS (Pending)
- **Phase 6**: Verification, Vitest, Playwright E2E, QA Report (Pending)

