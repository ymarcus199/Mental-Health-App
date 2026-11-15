# Mann Saathi (मन साथी / ಮನ್ ಸಾಥಿ)

**Multilingual AI-Powered Mental Health Support Companion for College Students**  
*Languages supported: English, Hindi (हिन्दी / Hinglish), Kannada (ಕನ್ನಡ / Kanglish)*

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg)](https://fastapi.tiangolo.com/)
[![React 18](https://img.shields.io/badge/React-18-61dafb.svg)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.5+-3178c6.svg)](https://www.typescriptlang.org/)
[![Tailwind CSS](https://img.shields.io/badge/TailwindCSS-3.4-38bdf8.svg)](https://tailwindcss.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 1. Product Overview & Key Capabilities

Mann Saathi is an empathetic, student-first emotional support companion designed to reduce psychological distress, foster emotional awareness, and connect university students to verified professional care.

### Core Student Features
- **Empathetic Companion Chat**: Context-aware dialogue in English, Hindi, and Kannada that adapts to the student's distress level and emotions while strictly preventing repetitive replies via an anti-repetition engine.
- **Encrypted Daily Journaling**: Private student reflection space with field-level encryption at rest; users can write, view, and purge reflections anytime.
- **Mood Tracking & Visualization**: 5-point emotional check-in with interactive Recharts mood history graphs and weekly summary statistics.
- **Standardized Screenings**: Multilingual self-assessments for depression (**PHQ-9**) and anxiety (**GAD-7**) with clinically verified score bands and safety flags.
- **Curated Self-Care Guides**: 16 evidence-based student wellness resources (box breathing, 5-4-3-2-1 grounding, sleep hygiene, exam stress planning) with an interactive breathing exercise widget.
- **Emergency SOS & Hospital Proximity**: Floating 1-click SOS button displaying 6 verified Indian crisis helplines (with instant `tel:` tap-to-call links) and zero-trace OpenStreetMap nearby psychiatric/medical facility search.
- **Complete Data Sovereignty**: 1-click JSON data export (`GET /api/me/export`), complete activity wipe (`DELETE /api/me/data`), and permanent account destruction (`DELETE /api/me`).

---

## 2. Hard Safety & Zero-Trace Privacy Principles

1. **Supportive, Not Diagnostic**:
   - The application **never** diagnoses clinical disorders (e.g. it never outputs "you have depression").
   - The application **never** prescribes or recommends psychiatric medications or dosages.
   - The application **never** describes methods or instructions for self-harm.
2. **Deterministic Crisis Path**:
   - Safety checks run **strictly BEFORE** any LLM call.
   - If suicidal intent or severe self-harm ideation is detected, the companion immediately returns a pre-written, localized compassionate response along with helpline cards. **The generative LLM is strictly bypassed on the crisis path.**
3. **Field-Level Encryption at Rest**:
   - User journal reflections, chat message history, and mood notes are encrypted using AES-128-CBC with HMAC-SHA256 (Fernet) prior to database insertion.
   - Direct inspection of the raw database file (`mann_saathi.db`) displays only URL-safe ciphertext tokens (`gAAAAA...`).
4. **Zero-Trace Location & Search Privacy**:
   - **No Coordinates in Database**: User coordinates (`lat`, `lon`) and geocode search queries (`q`) are **never persisted** to the database or stored in user profiles.
   - **No Coordinates in Logs**: Application loggers record only execution durations, status codes, and result counts. Exact user coordinates and search strings are **never written to log files or telemetry**.
   - **Transient In-Memory Caching Only**: Nearby hospital queries are cached transiently in-memory for 10 minutes (keyed by coordinates rounded to 2 decimal places to prevent exact user tracing) with an LRU cap of 500 entries. Geocode results are cached for 24 hours.

---

## 3. Verified Helplines Notice

> [!IMPORTANT]
> **Helpline Verification & Re-Verification Notice**  
> All crisis helplines in `backend/app/data/helplines.json` and `frontend/src/data/bundledHelplines.ts` were strictly verified as of **November 10, 2026** (`last_verified: "2026-11-10"`).  
> Before any live institutional deployment, all telephone numbers, toll-free operational hours, and language routing **must be re-verified with the respective government bodies and institutions**:
> 
> - **Tele-MANAS** (Ministry of Health & Family Welfare, Govt. of India): `14416` (24/7, Toll-Free, 20+ Languages)
> - **KIRAN** (Ministry of Social Justice & Empowerment, Govt. of India): `1800-599-0019` (24/7, Toll-Free, 13 Languages)
> - **iCall** (Tata Institute of Social Sciences): `9152987821` (Mon–Sat daytime)
> - **Vandrevala Foundation**: `9999 666 555` (24/7, Multi-language)
> - **NIMHANS Helpline** (Bengaluru): `080-46110007` (24/7)
> - **National Emergency**: `112` (Police, Ambulance, Fire)
> 
> *No additional or unverified telephone numbers are permitted in the application codebase.*

---

## 4. Technology Stack & Architecture

- **Backend**: Python 3.11+, FastAPI, Uvicorn, SQLAlchemy 2.0 (Async), aiosqlite / SQLite (dev) switchable to PostgreSQL via `DATABASE_URL`, Pydantic v2, SlowAPI rate limiting, Cryptography (Fernet AES-128-CBC + HMAC-SHA256).
- **Frontend**: React 18 + Vite + TypeScript (Strict), Tailwind CSS, react-router v6, react-i18next, TanStack Query v5, Recharts, Lucide Icons, Leaflet (zero-API-key OpenStreetMap tiles), Vitest + React Testing Library, Playwright E2E.
- **AI & Safety Pipeline**:
  - Pluggable `LLMProvider` interface wrapping official Google GenAI SDK (`google-genai`).
  - Automatic fallback to localized template bank (`fallback_replies.json`) on network timeout (>10s) or missing `GEMINI_API_KEY`.
  - 3-Layer deterministic crisis detector (1,000+ lexicon items across 5 representations, severe distress probability $\ge 0.60$, skippable LLM JSON validator).
  - Anti-repetition engine combining token-set Jaccard similarity and SequenceMatcher ratios.
- **Machine Learning**: scikit-learn, transformers, torch (CPU), numpy, pandas, joblib.

---

## 5. Setup & Running Instructions (Windows PowerShell)

### Prerequisites
- Python 3.11 or newer (`python --version`)
- Node.js 18 or newer (`node --version`)
- Git

---

### Step 1: Clone Repository
```powershell
git clone <repository-url>
cd "MINI PROJECT 11"
```

---

### Step 2: Backend Setup
```powershell
cd backend

# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
Copy-Item .env.example .env

# Run database migrations
.\.venv\Scripts\alembic.exe upgrade head

# Return to root
cd ..
```

*Note: If `JWT_SECRET` or `ENCRYPTION_KEY` are left empty in `.env`, the backend will securely auto-generate development keys upon startup.*

---

### Step 3: Frontend Setup
```powershell
cd frontend

# Install Node dependencies
npm install

# Return to root
cd ..
```

---

### Step 4: Run the Application

#### Option A: One-Command Startup (Runs Both Servers)
From the repository root:
```powershell
.\scripts\start_app.ps1
```
To stop both servers cleanly:
```powershell
.\scripts\stop_app.ps1
```

### Preflight Health & Verification
Before running a presentation or evaluation, verify all ports, dependencies, database keys, and test suites with:
```powershell
.\scripts\preflight_check.ps1
```

### Demo Data Seeding & Reset
To populate or reset the demo account (`demo.student@mannsaathi.org` / `DemoStudent2026!`) with 14 days of mood logs and CBT journal entries:
```powershell
python scripts\seed_demo_data.py --reset
```

### Clean Project Backup Archive
To create a clean `.zip` archive excluding `.venv`, `node_modules`, `*.db`, and sensitive `.env`:
```powershell
.\scripts\make_backup.ps1
```
*(To include `.env` for private deployment, pass `-IncludeSecrets`. To include pre-trained ML model weight artifacts `*.joblib` and `*.pt`, pass `-IncludeModels`).*

> [!NOTE]
> **Fresh Machine Setup & Retraining**: If restoring from a backup archive created without `-IncludeModels`, model files can be regenerated on any machine in under 3 seconds using the bundled training scripts:
> ```powershell
> cd backend
> .\.venv\Scripts\python.exe ml/train_distress.py
> .\.venv\Scripts\python.exe ml/train_emotion.py
> ```

#### Option B: Separate PowerShell Terminals
**Terminal 1 (Backend - Port 8000)**:
```powershell
.\run_backend.ps1
# Or manually:
cd backend; .\.venv\Scripts\uvicorn.exe app.main:app --host 127.0.0.1 --port 8000 --reload
```

**Terminal 2 (Frontend - Port 5173)**:
```powershell
.\run_frontend.ps1
# Or manually:
cd frontend; npm run dev -- --host 127.0.0.1 --port 5173
```

- **Frontend App**: `http://localhost:5173`
- **Backend Swagger Docs**: `http://localhost:8000/docs`
- **Backend Health Check**: `http://localhost:8000/health`

---

## 6. Machine Learning Training & Model Comparison

The repository includes a comprehensive, reproducible training and evaluation pipeline comparing 5 text classifiers for distress detection across three classes (`low`, `moderate`, `severe`) on `ml/data/seed_distress.csv`.

> [!WARNING]
> **Dataset Disclaimer & Optimistic Bias**: The dataset contains 540 synthetic multilingual student messages. Because the samples are curated with clear emotional polarity, evaluation metrics on the test split are inherently optimistic. In real-world campus deployments with ambiguous or colloquial phrasing, variance will increase. An overfitting check (train vs. test scores and 5-fold cross-validation) is performed for every architecture.

### Training Commands
```powershell
cd backend
# 1. Classical Distress Model Training & Selection (LogisticRegression, SVM, RandomForest)
.\.venv\Scripts\python.exe ml/train_distress.py

# 2. Emotion Classifier Training (OneVsRest Multi-label on TF-IDF)
.\.venv\Scripts\python.exe ml/train_emotion.py

# 3. 5-Model Benchmark (Classical ML + Deep Learning BiLSTM & TextCNN)
.\.venv\Scripts\python.exe ml/train_distress_deep.py
```

### Background Model Loading & Zero-Downtime Fallback Architecture
The live FastAPI server loads machine learning models safely and asynchronously:
1. **Asynchronous Background Loading**: Upon server startup (`lifespan` in `backend/app/main.py`), daemon threads asynchronously load `distress_model.joblib` and `emotion_model.joblib` without blocking incoming HTTP requests.
2. **Instant Rule-Based Fallback**: If a model artifact has not yet finished loading, is missing from disk, or throws an unhandled exception during inference, the pipeline immediately falls back to the deterministic keyword/stem rule-based classifier with zero user-visible downtime and zero latency penalty.
3. **Deterministic Safety Shield**: Acute suicidal ideation and crisis expressions are captured by the Layer 1 lexicon shield **before** calling either ML model or the LLM. The crisis path never relies on ML inference.
4. **Verifying Live Classifier Mode**:
   Call `GET /health` or `GET /api/health` to inspect the live status of each classifier:
   ```json
   {
     "status": "healthy",
     "database": "ok",
     "encryption": "active",
     "ml": {
       "distress": {
         "mode": "trained",
         "model_name": "LogisticRegression",
         "timestamp": "2026-11-15T04:34:17.631725+00:00"
       },
       "emotion": {
         "mode": "trained",
         "model_name": "OneVsRestClassifier",
         "timestamp": "2026-11-15T04:34:30.431948+00:00"
       },
       "distress_mode": "trained-model (LogisticRegression)",
       "emotion_mode": "trained-model (OneVsRestClassifier)",
       "active_encoder": "google/muril-base-cased (fallback target)"
     }
   }
   ```
   If model files are omitted or unreadable, `mode` gracefully reports `"rule-based"`.

### 5-Model Performance Scorecard (`backend/ml/models/metrics.json`)
Per safety requirements, models are evaluated with primary priority on **Recall on the Severe class** (minimizing missed crises):

| Model | Architecture | Accuracy | Macro F1 | Severe Recall | Severe Precision | Severe F1 | Train F1 (Overfit Gap) | 5-Fold CV Severe Recall | Selected Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Logistic Regression** | Classical ML (TF-IDF) | **1.000** | **1.000** | **1.000** | 1.000 | 1.000 | 1.000 (+0.000) | **0.986** | **YES (Deployed Winner)** |
| **SVM (LinearSVC/RBF)** | Classical ML (TF-IDF) | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 (+0.000) | 0.986 | Validated Alternative |
| **Random Forest** | Classical ML (TF-IDF) | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 (+0.000) | 0.951 | Baseline Benchmark |
| **BiLSTM** | Deep Learning (PyTorch) | 0.991 | 0.991 | 0.972 | 1.000 | 0.986 | 1.000 (+0.009) | N/A | Deep Benchmark |
| **1D CNN (TextCNN)** | Deep Learning (PyTorch) | 0.991 | 0.991 | 0.972 | 1.000 | 0.986 | 1.000 (+0.009) | N/A | Deep Benchmark |

*Visual chart and formatted Markdown table are saved to `backend/ml/models/comparison.png` and `backend/ml/models/comparison_table.md`.*

### Architectural Rationale: Lightweight Embeddings vs. Heavy Transformers
For the deep models (`BiLSTM` and `TextCNN`), a lightweight learned Embedding layer (dim=64) with subword character n-grams trained from scratch was selected over frozen IndicBERT/MuRIL encoders:
1. **Zero External Downloads**: Eliminates large ~500 MB model downloads (`google/muril-base-cased` / `ai4bharat/indic-bert`).
2. **CPU-Friendly Speed**: Evaluates in <2 seconds on standard laptop CPUs without GPU requirements.
3. **Offline Safety**: Fully self-contained without external HuggingFace API or network dependencies.
4. **Safety Retention**: The live application strictly retains `LogisticRegression` (with rule-based fallback and deterministic Layer 1 crisis lexicon) to ensure maximum severe recall and zero inference latency.

---

## 7. Automated Testing & Verification Suite

### Backend Quality Suite
```powershell
cd backend

# 1. Lint check
.\.venv\Scripts\ruff.exe check .

# 2. Code format verification
.\.venv\Scripts\ruff.exe format --check .

# 3. Strict type checking
.\.venv\Scripts\mypy.exe app ml

# 4. Full Pytest suite (117 tests including 4 model safety & fallback tests, and 704-sentence Crisis Red Team benchmark)
.\.venv\Scripts\pytest.exe -v
```

### Presentation & Defense Documentation
Detailed technical materials and viva resources are available in `docs/`:
- **[DEMO_SCRIPT.md](docs/DEMO_SCRIPT.md)**: Minute-by-minute 5-minute presentation guide with exact bilingual phrases and contingency notes.
- **[VIVA_QA.md](docs/VIVA_QA.md)**: 27 rigorous viva examination questions and answers covering ethics, ML trade-offs, Fernet cryptography, and hospital failovers.
- **[SLIDE_CONTENT.md](docs/SLIDE_CONTENT.md)**: 14-slide academic presentation deck outline with architecture diagrams and benchmark tables.
- **[CRISIS_REVIEW_SHEET.csv](docs/CRISIS_REVIEW_SHEET.csv)**: 704-sentence adversarial crisis evaluation dataset with 100% recall across 5 language variants.
- **[TRANSLATION_REVIEW_hi.csv](docs/TRANSLATION_REVIEW_hi.csv)** & **[TRANSLATION_REVIEW_kn.csv](docs/TRANSLATION_REVIEW_kn.csv)**: 629 user-facing strings exported for clinical translation review.
- **[Screenshots Catalog](docs/screenshots/INDEX.md)**: 33 production screenshots at 1920×1080 and 360×640 across English, Hindi, and Kannada.
- **[Video Walkthrough Backup](docs/demo_backup/mann_saathi_demo_walkthrough.webm)**: Playwright-recorded end-to-end demonstration video for offline presentations.

### Frontend Quality Suite
```powershell
cd frontend

# 1. ESLint (0 errors, 0 warnings enforced)
npm run lint

# 2. TypeScript strict typecheck
npm run typecheck

# 3. Vitest Component tests (31 tests)
npm run test

# 4. Vite production build
npm run build
```

### Playwright Multi-Viewport E2E Verification
Verifies the complete user flow (Guest Login → Multilingual switch → Chat message → Anti-repeat → Mood check-in → Encrypted journal → PHQ-9 screener → Crisis phrase triggering SOS modal with working `tel:` links → Nearby hospital check → Data export → Permanent account deletion):
```powershell
cd frontend
node test_all_viewports.cjs
```
*Screenshots captured across 360px, 768px, 1280px, and 1920px viewports are saved to `frontend/screenshots/e2e_flow/`.*

---

## 8. Responsible AI Disclosures & Limitations

1. **Synthetic Training Dataset**:
   The baseline distress and emotion models are trained on `backend/ml/data/seed_distress.csv` containing 540 synthetic student messages. While effective for structural evaluation, deployment in real clinical settings requires real-world data audited by licensed clinicians.
2. **Native Clinical Review & Translation Validation Flag**:
   Screening questionnaires (PHQ-9 and GAD-7) and psychoeducational self-care resources in Hindi and Kannada are marked with:
   ```json
   "needs_native_review": true
   ```
   While translations use culturally grounded idioms and preserve standardized clinical score thresholds, they have not undergone formal psychometric field trials with bilingual student cohorts. Prior to live campus deployment, accredited clinical psychologists fluent in regional languages must conduct diagnostic equivalence reviews.
3. **Overpass API Mirror Dependency**:
   The hospital proximity finder queries OpenStreetMap Overpass mirrors. In high-traffic periods, external mirrors may rate-limit or experience latency. The application handles this gracefully by displaying cached results and ensuring emergency helpline cards are always visible.
4. **Non-Medical Disclaimer**:
   Mann Saathi is an AI companion for emotional wellbeing and psychoeducation. It is **not** a licensed healthcare provider, diagnostic instrument, or suicide prevention intervention service.

---

## 9. Phase Roadmap & Verification Status

- [x] **Phase 0: Plan & Risk Assessment**: Architectural plan, safety risk matrix, acceptance criteria. (Completed & Verified)
- [x] **Phase 1: Backend Foundation**: FastAPI, Async SQLAlchemy, SQLite, JWT auth, Fernet encryption, SlowAPI rate limiting. (Completed & Verified)
- [x] **Phase 2: Safety & ML Engine**: 3-layer crisis detector, distress & emotion classification, companion orchestrator with fallback bank. (Completed & Verified)
- [x] **Phase 3: Multilingual Content**: PHQ-9 & GAD-7 scoring bands, 16 student self-care guides, exact 6 helplines. (Completed & Verified)
- [x] **Phase 4: Hospital Finder**: Zero-trace OpenStreetMap Overpass query with mirror failover and Nominatim geocoding. (Completed & Verified)
- [x] **Phase 5: Frontend & Responsive Redesign**: React 18, Vite, Tailwind CSS, desktop sidebar (1024px+), tablet (768px), mobile (<768px), PWA. (Completed & Verified)
- [x] **Phase 6: QA, Verification & Documentation**: 117 Pytest, 31 Vitest, Playwright 4-viewport E2E, `QA_REPORT.md`, `ARCHITECTURE.md`. (Completed & Verified)

---

## 10. License & Acknowledgements

- Built for Indian college student wellbeing with support for English, Hindi, and Kannada.
- Crisis helpline data verified with **Tele-MANAS**, **KIRAN**, **iCall**, **Vandrevala Foundation**, and **NIMHANS**.
- Mapping and hospital data powered by **OpenStreetMap** contributors.
