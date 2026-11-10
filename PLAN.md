# Mann Saathi — Implementation Plan (Phase 0)

> **Generated:** 2026-11-10  
> **Status:** Awaiting approval before Phase 1 begins.

---

## Table of Contents

1. [Implementation Plan Overview](#1-implementation-plan-overview)
2. [Folder Structure](#2-folder-structure)
3. [Phase Task Lists](#3-phase-task-lists)
4. [Risks, Ambiguities & Resolutions](#4-risks-ambiguities--resolutions)
5. [Environment Variables & External Services](#5-environment-variables--external-services)

---

## 1. Implementation Plan Overview

Mann Saathi is a multilingual (English, Hindi, Kannada) mental-health support companion web app for college students. The architecture is a FastAPI backend with SQLite (dev) / PostgreSQL (prod), a React + Vite + TypeScript frontend, and ML models (IndicBERT-based distress/emotion classifiers with rule-based fallbacks).

### Architecture Flow

```
User Input
  → Language Detection (langdetect / fastText)
  → Crisis Check (deterministic, 3-layer, runs BEFORE any LLM call)
      ├─ Layer 1: Multilingual lexicon match (crisis_lexicon.json)
      ├─ Layer 2: Distress classifier output == "severe" (prob > threshold)
      └─ Layer 3: LLM safety classification (skipped if LLM unavailable)
  → IF CRISIS: Return pre-written localized crisis message + SOS payload (NO LLM)
  → IF NOT CRISIS:
      → Distress Classifier (IndicBERT embeddings → sklearn)
      → Emotion Classifier (IndicBERT embeddings → sklearn)
      → Build LLM Prompt (system prompt + context + style rotation)
      → Call LLM (Gemini via google-genai SDK)
          ├─ Success: Anti-repeat check → return reply
          └─ Failure/Timeout: Fallback reply bank (fallback_replies.json)
      → Persist encrypted messages → Return response
```

### Phasing Strategy

| Phase | Focus | Dependencies |
|-------|-------|-------------|
| 1 | Backend foundation: models, auth, encryption, API routes, tests | None |
| 2 | Safety + ML: crisis detection, distress/emotion classifiers, companion orchestration | Phase 1 |
| 3 | Data content: screening instruments, resources, helplines JSON files | Phase 1 |
| 4 | Hospital finder: Overpass API integration, geocoding | Phase 1 |
| 5 | Frontend: full React app, all pages, i18n, PWA | Phases 1-4 |
| 6 | Testing & verification: full test suites, lint, E2E, acceptance checklist | Phases 1-5 |

> [!IMPORTANT]
> Phases 2, 3, and 4 depend on Phase 1 but are independent of each other and can be built in any order after Phase 1.

---

## 2. Folder Structure

```
mann-saathi/
├── README.md
├── ARCHITECTURE.md
├── QA_REPORT.md
├── .env.example
├── .gitignore
├── Makefile
├── docker-compose.yml                    # Optional, must work if included
│
├── backend/
│   ├── pyproject.toml                    # Dependencies, ruff config, pytest config
│   ├── requirements.txt                  # Pinned deps for pip users
│   ├── alembic.ini
│   ├── alembic/
│   │   ├── env.py
│   │   ├── script.py.mako
│   │   └── versions/                     # Migration files
│   │
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                       # FastAPI app factory, startup, middleware
│   │   ├── config.py                     # Settings from env via Pydantic BaseSettings
│   │   ├── db.py                         # SQLAlchemy engine, session, Base
│   │   ├── security.py                   # JWT creation/verification, password hashing
│   │   ├── deps.py                       # Dependency injection (get_db, get_current_user)
│   │   │
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── user.py                   # User
│   │   │   ├── mood.py                   # MoodEntry
│   │   │   ├── journal.py                # JournalEntry
│   │   │   ├── chat.py                   # ChatSession, ChatMessage
│   │   │   └── screening.py             # ScreeningResult
│   │   │
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py                   # Register, Login, Token, GuestCreate
│   │   │   ├── user.py                   # UserRead, UserUpdate
│   │   │   ├── mood.py                   # MoodCreate, MoodRead, MoodSummary
│   │   │   ├── journal.py                # JournalCreate, JournalRead
│   │   │   ├── chat.py                   # ChatMessageCreate, ChatResponse
│   │   │   ├── screening.py             # ScreeningSubmit, ScreeningResult
│   │   │   ├── resources.py             # Resource, Helpline
│   │   │   └── hospitals.py             # HospitalResult
│   │   │
│   │   ├── routers/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py                   # /api/auth/*
│   │   │   ├── me.py                     # /api/me/*
│   │   │   ├── chat.py                   # /api/chat/*
│   │   │   ├── mood.py                   # /api/mood/*
│   │   │   ├── journal.py               # /api/journal/*
│   │   │   ├── screening.py             # /api/screening/*
│   │   │   ├── resources.py             # /api/resources, /api/helplines
│   │   │   ├── hospitals.py             # /api/hospitals
│   │   │   └── health.py                # /api/health
│   │   │
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── llm.py                    # LLMProvider interface + GeminiProvider
│   │   │   ├── companion.py             # Chat turn orchestration
│   │   │   ├── crisis.py                 # 3-layer deterministic crisis detection
│   │   │   ├── distress.py              # Distress classifier (ML + rule fallback)
│   │   │   ├── emotion.py               # Emotion classifier (ML + rule fallback)
│   │   │   ├── language.py              # Language detection + normalization
│   │   │   ├── antirepeat.py            # Reply deduplication / similarity check
│   │   │   ├── screening.py             # PHQ-9 / GAD-7 scoring logic
│   │   │   ├── hospitals.py             # Overpass API queries + caching
│   │   │   └── encryption.py            # Fernet encrypt/decrypt helpers
│   │   │
│   │   └── data/
│   │       ├── helplines.json
│   │       ├── crisis_lexicon.json
│   │       ├── fallback_replies.json
│   │       ├── resources_en.json
│   │       ├── resources_hi.json
│   │       ├── resources_kn.json
│   │       ├── screening_phq9_en.json
│   │       ├── screening_phq9_hi.json
│   │       ├── screening_phq9_kn.json
│   │       ├── screening_gad7_en.json
│   │       ├── screening_gad7_hi.json
│   │       └── screening_gad7_kn.json
│   │
│   ├── ml/
│   │   ├── README.md                     # Training instructions, data limitations
│   │   ├── train_distress.py            # Train distress classifier
│   │   ├── train_emotion.py             # Train emotion classifier
│   │   ├── evaluate.py                   # Evaluate & compare models
│   │   ├── data/
│   │   │   ├── seed_distress.csv        # ≥60 samples × 3 classes × 3 languages
│   │   │   └── seed_emotion.csv         # Multi-label emotion training data
│   │   └── models/                       # .gitignore'd — saved model artifacts
│   │       └── .gitkeep
│   │
│   └── tests/
│       ├── __init__.py
│       ├── conftest.py                   # Fixtures: test client, test DB, test user
│       ├── test_auth.py
│       ├── test_me.py
│       ├── test_chat.py
│       ├── test_mood.py
│       ├── test_journal.py
│       ├── test_screening.py
│       ├── test_resources.py
│       ├── test_hospitals.py
│       ├── test_crisis.py
│       ├── test_encryption.py
│       ├── test_antirepeat.py
│       ├── test_companion.py
│       └── test_rate_limit.py
│
└── frontend/
    ├── package.json
    ├── tsconfig.json
    ├── tsconfig.node.json
    ├── vite.config.ts
    ├── tailwind.config.ts
    ├── postcss.config.js
    ├── index.html
    ├── .eslintrc.cjs
    │
    ├── public/
    │   ├── manifest.json                 # PWA manifest
    │   ├── sw.js                         # Service worker (static assets only)
    │   ├── favicon.ico
    │   └── icons/                        # PWA icons (192, 512)
    │
    ├── src/
    │   ├── main.tsx
    │   ├── App.tsx
    │   │
    │   ├── app/
    │   │   ├── router.tsx                # react-router config
    │   │   └── providers.tsx             # QueryClient, i18n, theme providers
    │   │
    │   ├── api/
    │   │   ├── client.ts                 # Axios instance with interceptors
    │   │   ├── auth.ts
    │   │   ├── chat.ts
    │   │   ├── mood.ts
    │   │   ├── journal.ts
    │   │   ├── screening.ts
    │   │   ├── resources.ts
    │   │   └── hospitals.ts
    │   │
    │   ├── hooks/
    │   │   ├── useAuth.ts
    │   │   ├── useChat.ts
    │   │   ├── useMood.ts
    │   │   ├── useJournal.ts
    │   │   ├── useScreening.ts
    │   │   ├── useLanguage.ts
    │   │   └── useSpeech.ts
    │   │
    │   ├── pages/
    │   │   ├── Welcome.tsx
    │   │   ├── Home.tsx
    │   │   ├── Chat.tsx
    │   │   ├── Journal.tsx
    │   │   ├── MoodTracker.tsx
    │   │   ├── Resources.tsx
    │   │   ├── ScreeningFlow.tsx
    │   │   ├── Settings.tsx
    │   │   └── NotFound.tsx
    │   │
    │   ├── components/
    │   │   ├── layout/
    │   │   │   ├── BottomNav.tsx
    │   │   │   ├── Header.tsx
    │   │   │   ├── AppShell.tsx
    │   │   │   └── OfflineBanner.tsx
    │   │   ├── chat/
    │   │   │   ├── ChatBubble.tsx
    │   │   │   ├── ChatInput.tsx
    │   │   │   ├── TypingIndicator.tsx
    │   │   │   └── MoodChip.tsx
    │   │   ├── mood/
    │   │   │   ├── MoodPicker.tsx
    │   │   │   ├── MoodCalendar.tsx
    │   │   │   ├── MoodChart.tsx
    │   │   │   └── MoodSummary.tsx
    │   │   ├── journal/
    │   │   │   ├── JournalEditor.tsx
    │   │   │   └── JournalList.tsx
    │   │   ├── screening/
    │   │   │   ├── QuestionCard.tsx
    │   │   │   ├── ProgressBar.tsx
    │   │   │   └── ResultScreen.tsx
    │   │   ├── resources/
    │   │   │   ├── ResourceCard.tsx
    │   │   │   ├── BreathingExercise.tsx
    │   │   │   └── CategoryFilter.tsx
    │   │   ├── sos/
    │   │   │   ├── SOSModal.tsx
    │   │   │   ├── HelplineCard.tsx
    │   │   │   └── HospitalList.tsx
    │   │   ├── auth/
    │   │   │   ├── LoginForm.tsx
    │   │   │   └── RegisterForm.tsx
    │   │   └── common/
    │   │       ├── LoadingSkeleton.tsx
    │   │       ├── ErrorBoundary.tsx
    │   │       ├── ConfirmDialog.tsx
    │   │       ├── EmptyState.tsx
    │   │       └── SOSButton.tsx
    │   │
    │   ├── i18n/
    │   │   ├── index.ts                  # i18next init
    │   │   ├── en.json
    │   │   ├── hi.json
    │   │   └── kn.json
    │   │
    │   ├── lib/
    │   │   ├── constants.ts
    │   │   ├── types.ts
    │   │   ├── helplines.ts              # Static helpline data (offline fallback)
    │   │   └── utils.ts
    │   │
    │   └── styles/
    │       └── globals.css               # Tailwind directives, fonts
    │
    ├── tests/
    │   ├── setup.ts
    │   ├── MoodLogger.test.tsx
    │   ├── Chat.test.tsx
    │   ├── LanguageSwitch.test.tsx
    │   ├── SOSModal.test.tsx
    │   └── i18n.test.ts                  # Key-set parity check
    │
    └── e2e/
        ├── playwright.config.ts
        └── full-flow.spec.ts             # The E2E scenario from SPEC Phase 6
```

---

## 3. Phase Task Lists

### Phase 1 — Backend Foundation

| # | Task | Status |
|---|------|--------|
| 1.1 | Initialize `backend/` with `pyproject.toml`, pin all dependencies (FastAPI, SQLAlchemy 2.x, Alembic, Pydantic v2, passlib[argon2], python-jose, cryptography, slowapi, httpx, pytest, pytest-asyncio, ruff, uvicorn) | ✅ Completed |
| 1.2 | Create `app/config.py` — Pydantic `BaseSettings` loading from `.env` (DATABASE_URL, ENCRYPTION_KEY, JWT_SECRET, CORS_ORIGINS, etc.) with dev defaults and production guards | ✅ Completed |
| 1.3 | Create `app/db.py` — async SQLAlchemy engine + session factory, SQLite for dev, configurable to PostgreSQL | ✅ Completed |
| 1.4 | Create `app/services/encryption.py` — Fernet encrypt/decrypt helpers; refuse to start in production if ENCRYPTION_KEY is unset; auto-generate + warn in dev | ✅ Completed |
| 1.5 | Create `app/security.py` — Argon2 password hashing, JWT access token creation/verification (12h expiry) | ✅ Completed |
| 1.6 | Create SQLAlchemy models: User, MoodEntry, JournalEntry, ChatSession, ChatMessage, ScreeningResult — all with created_at, user-owned rows with user_id FK + ON DELETE CASCADE, encrypted fields marked | ✅ Completed |
| 1.7 | Set up Alembic: `alembic.ini`, `env.py`, generate initial migration | ✅ Completed |
| 1.8 | Create Pydantic v2 schemas for all entities (auth, user, mood, journal, chat, screening, resources, hospitals) | ✅ Completed |
| 1.9 | Create `app/deps.py` — dependency injection: `get_db`, `get_current_user` (JWT bearer), optional user for public endpoints | ✅ Completed |
| 1.10 | Create router `auth.py` — POST /api/auth/register, POST /api/auth/login, POST /api/auth/guest | ✅ Completed |
| 1.11 | Create router `me.py` — GET /api/me, PATCH /api/me, GET /api/me/export, DELETE /api/me/data, DELETE /api/me | ✅ Completed |
| 1.12 | Create router `mood.py` — POST /api/mood, GET /api/mood (with from/to filters), GET /api/mood/summary, DELETE /api/mood/{id} | ✅ Completed |
| 1.13 | Create router `journal.py` — POST /api/journal, GET /api/journal, DELETE /api/journal/{id} | ✅ Completed |
| 1.14 | Create router `chat.py` — POST /api/chat/message (stub: echo or simple reply, full logic in Phase 2), GET /api/chat/history, DELETE /api/chat/history | ✅ Completed |
| 1.15 | Create router `screening.py` — GET /api/screening/{type}?lang=, POST /api/screening/{type} (scoring logic) | ✅ Completed |
| 1.16 | Create router `resources.py` — GET /api/resources?lang=, GET /api/helplines?lang= (load from JSON files, stub data files with minimal valid content) | ✅ Completed |
| 1.17 | Create router `hospitals.py` — GET /api/hospitals?lat=&lon=&radius= (stub: structure only, full Overpass logic in Phase 4) | ✅ Completed |
| 1.18 | Create router `health.py` — GET /api/health (DB connectivity, model status, encryption status) | ✅ Completed |
| 1.19 | Wire `app/main.py` — include all routers, CORS, rate limiting (slowapi), security headers, input length middleware, startup/shutdown events | ✅ Completed |
| 1.20 | Create `.env.example` with all required and optional vars documented | ✅ Completed |
| 1.21 | Create Windows PowerShell automation scripts (`setup.ps1`, `run.ps1`, `test.ps1`) | ✅ Completed |
| 1.22 | Create `tests/conftest.py` — test DB (in-memory SQLite), test client, fixture for creating test users (registered + guest) | ✅ Completed |
| 1.23 | Write pytest tests: auth (register, login, guest, duplicate email, bad password) | ✅ Completed |
| 1.24 | Write pytest tests: authorization isolation (user A cannot access user B's data) | ✅ Completed |
| 1.25 | Write pytest tests: mood CRUD, journal CRUD | ✅ Completed |
| 1.26 | Write pytest tests: encryption verification (DB rows are ciphertext, not plaintext) | ✅ Completed |
| 1.27 | Write pytest tests: screening scoring at every severity boundary + item-9 flag | ✅ Completed |
| 1.28 | Write pytest tests: DELETE /me/data and DELETE /me leave zero rows for that user | ✅ Completed |
| 1.29 | Write pytest tests: GET /me/export returns only the user's own data | ✅ Completed |
| 1.30 | Write pytest tests: rate limiting triggers 429 | ✅ Completed |
| 1.31 | Run all tests, fix all failures. Run `ruff check` and `ruff format`, fix all issues. | ✅ Completed |

### Phase 2 — Safety + ML Pipeline

| # | Task | Status |
|---|------|--------|
| 2.1 | Create `app/services/language.py` — detect en/hi/kn including romanized (Hinglish/Kanglish); Unicode NFC normalization; strip noise, keep emojis → descriptive tokens | ✅ Completed |
| 2.2 | Create `app/data/crisis_lexicon.json` — ≥25 phrases per language (en, hi Devanagari, hi romanized, kn script, kn romanized) covering self-harm/suicide/disappearance expressions | ✅ Completed |
| 2.3 | Create `app/services/crisis.py` — 3-layer deterministic crisis detection: lexicon match (with negation handling), distress classifier "severe" check, LLM safety call (skippable). ANY layer triggers crisis. Priority = recall. | ✅ Completed |
| 2.4 | Create crisis response data: ≥3 pre-written compassionate message variants per language in `fallback_replies.json` (crisis section) | ✅ Completed |
| 2.5 | Create `ml/data/seed_distress.csv` — ≥60 hand-written student messages PER CLASS (low/moderate/severe) PER LANGUAGE (en/hi/kn) = ≥540 rows, labeled as synthetic seed | ✅ Completed |
| 2.6 | Create `ml/train_distress.py` — preprocess → IndicBERT mean-pooled embeddings → train & compare RandomForest, SVM, LogisticRegression; stratified split + cross-validation; report accuracy, precision, recall, F1 per class, confusion matrix; select best model by severe-class recall; save with joblib + metrics.json | ✅ Completed |
| 2.7 | Create `app/services/distress.py` — load trained model if exists, else rule-based fallback (lexicon + sentiment cues); expose active mode in /health | ✅ Completed |
| 2.8 | Create `ml/data/seed_emotion.csv` — multi-label emotion data (sad, anxious, stressed, lonely, angry, hopeless, tired, happy/calm) across 3 languages | ✅ Completed |
| 2.9 | Create `ml/train_emotion.py` — similar pipeline for multi-label emotion classification | ✅ Completed |
| 2.10 | Create `app/services/emotion.py` — ML classifier with rule-based fallback | ✅ Completed |
| 2.11 | Create `app/services/llm.py` — `LLMProvider` abstract interface + `GeminiProvider` implementation using google-genai SDK; model from GEMINI_MODEL env; 10s timeout; fallback on failure | ✅ Completed |
| 2.12 | Create `app/services/antirepeat.py` — compare new reply with last 8 via normalized token-set Jaccard + difflib ratio; threshold 0.6; opening-sentence match check; regenerate up to 2 retries with raised temperature | ✅ Completed |
| 2.13 | Create `app/data/fallback_replies.json` — ≥8 distinct variants per emotion × distress level × language, naturally written (not mechanical translations) | ✅ Completed |
| 2.14 | Create `app/services/companion.py` — full chat turn orchestration: validate → detect language → crisis check → distress/emotion classify → build LLM prompt (system prompt + 12 turns + style rotation among 5 styles) → LLM call → anti-repeat → fallback → resource suggestions → persist encrypted → return response | ✅ Completed |
| 2.15 | Update `app/routers/chat.py` — wire POST /api/chat/message to companion service | ✅ Completed |
| 2.16 | Create `ml/README.md` — explain training, seed data limitations, how to add real data | ✅ Completed |
| 2.17 | Write pytest tests: crisis detector with ≥15 crisis + ≥15 non-crisis sentences per language (en, hi, kn, romanized), zero missed crisis phrases | ✅ Completed |
| 2.18 | Write pytest tests: companion fallback when LLM raises error | ✅ Completed |
| 2.19 | Write pytest tests: anti-repeat (simulate 10 similar turns, assert no near-duplicates) | ✅ Completed |
| 2.20 | Train models, record metrics.json, run all tests, fix all failures | ✅ Completed |

### Phase 3 — Data Content

| # | Task | Status |
|---|------|--------|
| 3.1 | Create `screening_phq9_en.json` — exact standard PHQ-9 items, response options 0-3, standard scoring bands | ✅ Completed |
| 3.2 | Create `screening_phq9_hi.json` and `screening_phq9_kn.json` — Hindi and Kannada translations with `"needs_native_review": true` | ✅ Completed |
| 3.3 | Create `screening_gad7_en.json` — exact standard GAD-7 items, response options 0-3, standard scoring bands | ✅ Completed |
| 3.4 | Create `screening_gad7_hi.json` and `screening_gad7_kn.json` — translations with `"needs_native_review": true` | ✅ Completed |
| 3.5 | Implement `app/services/screening.py` — scoring logic: PHQ-9 bands (0-4/5-9/10-14/15-19/20-27), GAD-7 bands (0-4/5-9/10-14/15-21), item-9 flag triggers crisis SOS | ✅ Completed |
| 3.6 | Create `resources_en.json` — ≥15 items: box breathing, 4-7-8, 5-4-3-2-1 grounding, PMR, sleep hygiene, exam stress, study planning, loneliness, social media, talking to family/friends, when to see professional, useful links (Tele-MANAS, NIMHANS, govt orgs only, verified URLs) | ✅ Completed |
| 3.7 | Create `resources_hi.json` — ≥15 items in Hindi, naturally written (not mechanical translations) | ✅ Completed |
| 3.8 | Create `resources_kn.json` — ≥15 items in Kannada, naturally written | ✅ Completed |
| 3.9 | Create `helplines.json` — ONLY the 6 helplines from SPEC section 7, with name, number, tel link, hours, languages, description in en/hi/kn, `last_verified` field | ✅ Completed |
| 3.10 | Update screening router to load and serve actual question data | ✅ Completed |
| 3.11 | Write pytest tests: screening scoring at every boundary, item-9 flag logic | ✅ Completed |
| 3.12 | Add README note about re-verifying helpline numbers before deployment, and translation review status | ✅ Completed |
| 3.13 | Run all tests, fix all failures | ✅ Completed |

### Phase 4 — Hospital Finder

| # | Task | Status |
|---|------|--------|
| 4.1 | Implement `app/services/hospitals.py` — query OpenStreetMap Overpass API for amenity=hospital OR healthcare=psychiatrist/clinic; httpx with timeout; descriptive User-Agent; fallback across ≥2 Overpass mirrors | ✅ Completed |
| 4.2 | Implement in-memory cache (10 min TTL, coordinate rounding for cache keys) | ✅ Completed |
| 4.3 | Implement Haversine distance calculation, sort ascending, top 10 results | ✅ Completed |
| 4.4 | Return structured response: name, address, phone, lat, lon, distance_km, directions_url (Google Maps) | ✅ Completed |
| 4.5 | Handle edge cases: empty results (suggest widening radius), upstream failure (clear error, helplines remain visible), radius validation (default 5000m, max 25000m) | ✅ Completed |
| 4.6 | Add backend Nominatim geocoding endpoint for city/PIN → lat/lon fallback (proper usage policy, rate-limited) | ✅ Completed |
| 4.7 | Update `app/routers/hospitals.py` to use full service implementation | ✅ Completed |
| 4.8 | Write pytest tests: hospitals service with mocked Overpass (success, empty results, timeout, mirror failover) | ✅ Completed |
| 4.9 | Run all tests, fix all failures | ✅ Completed |

### Phase 5 — Frontend

| # | Task | Status |
|---|------|--------|
| 5.1 | Initialize `frontend/` — Vite + React 18 + TypeScript project; install Tailwind CSS, react-router, react-i18next, TanStack Query, Recharts, Axios | ✅ Completed |
| 5.2 | Configure Vite proxy (`/api` → `http://localhost:8000`), TypeScript strict mode, ESLint, Tailwind | ✅ Completed |
| 5.3 | Set up i18n: create `en.json`, `hi.json`, `kn.json` with ALL user-visible strings; no hardcoded English. Include Noto Sans Devanagari + Noto Sans Kannada fonts. | ✅ Completed |
| 5.4 | Create `api/client.ts` — Axios instance with baseURL, auth interceptor (JWT in header), 401 handler (redirect to welcome) | ✅ Completed |
| 5.5 | Create API modules: `auth.ts`, `chat.ts`, `mood.ts`, `journal.ts`, `screening.ts`, `resources.ts`, `hospitals.ts` | ✅ Completed |
| 5.6 | Create custom hooks: `useAuth`, `useChat`, `useMood`, `useJournal`, `useScreening`, `useLanguage`, `useSpeech` | ✅ Completed |
| 5.7 | Create layout components: `AppShell`, `BottomNav` (5 tabs), `Header` (settings gear), `OfflineBanner` | ✅ Completed |
| 5.8 | Create `SOSButton` — persistent red "Need help now?" on every screen | ✅ Completed |
| 5.9 | Create `SOSModal` — full-screen, calming, localized message, tap-to-call buttons for all helplines + 112, "Find hospitals" button, hospital list, dismissible only by "I'm okay for now". Auto-opens on crisis=true or item-9>0. Helplines bundled statically for offline access. | ✅ Completed |
| 5.10 | Create `Welcome` page — language picker (English / हिन्दी / ಕನ್ನಡ), preface text (exact text from SPEC), privacy summary, consent checkbox, "Continue anonymously" + "Create account / Log in" buttons | ✅ Completed |
| 5.11 | Create `LoginForm` and `RegisterForm` components | ✅ Completed |
| 5.12 | Create `Home` page — greeting, 5-emoji mood quick-log, today's suggestion, last check-in summary, quick links | ✅ Completed |
| 5.13 | Create `Chat` page — message bubbles, typing indicator, auto-scroll, Enter/Shift+Enter, disabled send while loading, retry on error, mic button (Web Speech API, feature-detected), "Log this mood?" chip, clear history, persistent disclaimer. Render text safely (no dangerouslySetInnerHTML). | ✅ Completed |
| 5.14 | Create `Journal` page — editor, save, dated list, view/delete, empty state, privacy note | ✅ Completed |
| 5.15 | Create `MoodTracker` page — manual log (1-5 + emotion tags + optional note), calendar heatmap, 7/30-day line chart (Recharts), summary insights, gentle check-in for 3+ day low mood, history list with delete | ✅ Completed |
| 5.16 | Create `Resources` page — category filter, expandable cards, interactive breathing exercise (animated circle with inhale/hold/exhale), useful links, PHQ-9/GAD-7 entry point | ✅ Completed |
| 5.17 | Create `ScreeningFlow` page — one question per screen, progress bar, back button, result screen with severity + next steps + helplines | ✅ Completed |
| 5.18 | Create `Settings` page — change language (instant apply), export data (JSON download), delete chat/mood/journal data (confirmation dialog), delete account (confirmation, verify deletion, redirect to welcome) | ✅ Completed |
| 5.19 | Create common components: `LoadingSkeleton`, `ErrorBoundary`, `ConfirmDialog`, `EmptyState` | ✅ Completed |
| 5.20 | Set up React Router with all routes, 404 page, auth guards | ✅ Completed |
| 5.21 | PWA setup: `manifest.json`, service worker (static assets only, NEVER cache API responses with user data), app icons | ✅ Completed |
| 5.22 | Styling polish: calm blue/green palette, ≥44px tap targets, WCAG AA contrast, focus states, dark mode (optional), responsive at 360px/768px/desktop, no layout shift on language switch | ✅ Completed |
| 5.23 | Add page titles, aria labels, keyboard navigation across all pages | ✅ Completed |
| 5.24 | Create `lib/helplines.ts` — static helpline data for offline SOS fallback | ✅ Completed |
| 5.25 | Error handling: global error boundary, error toasts, loading states, empty states | ✅ Completed |
| 5.26 | Hospital search UI: geolocation on user action, fallback search box (city/PIN → Nominatim), always show helplines | ✅ Completed |
| 5.27 | Run frontend build (`npm run build`), fix all TypeScript and ESLint errors | ✅ Completed |

### Phase 6 — Testing & Verification

| # | Task | Status |
|---|------|--------|
| 6.1 | Run and fix all existing backend pytest tests | ⬜ Pending |
| 6.2 | Add any missing backend tests per SPEC (crisis: ≥15 crisis + ≥15 non-crisis per language; anti-repeat; companion fallback; hospitals mock; rate limiting; data deletion; export isolation; encryption verification) | ⬜ Pending |
| 6.3 | Write Vitest component tests: mood logger, chat, language switch, SOS modal | ⬜ Pending |
| 6.4 | Write i18n test: en.json, hi.json, kn.json have identical key sets and no empty values | ⬜ Pending |
| 6.5 | Write Playwright E2E test: guest signup → switch to Hindi then Kannada → send chat messages (verify replies differ) → log mood → write journal → view mood chart → take PHQ-9 → type crisis phrase → verify SOS modal → hospital search (mock geolocation) → export data → delete all data → verify empty state | ⬜ Pending |
| 6.6 | Run `ruff check` + `ruff format` on backend, fix all issues | ⬜ Pending |
| 6.7 | Run `mypy` (or `pyright`) on backend, fix all type errors | ⬜ Pending |
| 6.8 | Run ESLint + `tsc --noEmit` on frontend, fix all issues | ⬜ Pending |
| 6.9 | Run production build of frontend (`npm run build`), verify no errors | ⬜ Pending |
| 6.10 | Test fresh-clone startup: follow README from scratch, verify both servers start with no errors | ⬜ Pending |
| 6.11 | Verify app works WITH and WITHOUT GEMINI_API_KEY (fallback replies) | ⬜ Pending |
| 6.12 | Verify all 3 languages across every screen; Devanagari + Kannada render correctly | ⬜ Pending |
| 6.13 | Verify chat anti-repeat: 10 consecutive similar messages → no repeated replies | ⬜ Pending |
| 6.14 | Verify crisis phrases in all 3 languages trigger deterministic SOS BEFORE any LLM call | ⬜ Pending |
| 6.15 | Verify helplines match SPEC section 7 exactly; tel: links work; 112 present; no others | ⬜ Pending |
| 6.16 | Verify hospitals list, distance, directions; failure states graceful | ⬜ Pending |
| 6.17 | Verify mood tracker: log, chart, summary, history, delete | ⬜ Pending |
| 6.18 | Verify journal: save, list, delete | ⬜ Pending |
| 6.19 | Verify PHQ-9/GAD-7 scoring at every boundary; item-9 triggers SOS | ⬜ Pending |
| 6.20 | Verify export works; delete-data and delete-account remove all rows (test query) | ⬜ Pending |
| 6.21 | Verify journal/chat/mood-note columns are encrypted at rest (inspect SQLite file) | ⬜ Pending |
| 6.22 | Verify no secrets or message contents in logs or git | ⬜ Pending |
| 6.23 | Verify responsive at 360px, 768px, desktop; keyboard accessible | ⬜ Pending |
| 6.24 | Write `README.md` — setup steps, env vars, architecture, ML training/eval, safety design, limitations | ⬜ Pending |
| 6.25 | Write `ARCHITECTURE.md` — diagram of request flow + component descriptions | ⬜ Pending |
| 6.26 | Write `QA_REPORT.md` — every acceptance checklist item with evidence | ⬜ Pending |
| 6.27 | Final pass: ensure all acceptance checklist items are verified with actual evidence | ⬜ Pending |

---

## 4. Risks, Ambiguities & Resolutions

### 4.1 Ambiguities in SPEC

| # | Issue | SPEC Reference | Proposed Resolution |
|---|-------|---------------|---------------------|
| A1 | **IndicBERT model availability**: SPEC says "ai4bharat/IndicBERTv2-MLM-only or the best available multilingual Indic encoder on Hugging Face." The exact model may have been renamed or superseded. | §5.4 | Use `ai4bharat/IndicBERTv2-MLM-only` if available on HuggingFace. If not, fall back to `ai4bharat/indic-bert` or `google/muril-base-cased` (MURIL — Google's multilingual model for Indian languages). Document the choice in `ml/README.md`. |
| A2 | **Screening question files vs. service**: SPEC lists screening JSON files per language in `app/data/` but also mentions a `services/screening.py`. | §3, §5 | JSON files hold the question text and translations. `services/screening.py` handles scoring logic, severity bands, and item-9 flag. Router loads questions from JSON and delegates scoring to the service. |
| A3 | **Chat router in Phase 1 vs. companion in Phase 2**: Phase 1 requires the chat router to exist, but the full companion logic is Phase 2. | §4, §5 | Phase 1 chat router will accept/persist messages and return a simple acknowledgment or echo. Phase 2 wires in the full companion orchestration. |
| A4 | **"Optional LSTM/CNN in a separate script"**: SPEC mentions optional deep learning classifiers but doesn't give a firm requirement. | §5.4 | Implement as `ml/train_distress_nn.py` (separate script) only if time permits. Not a blocker — the sklearn pipeline is the primary deliverable. Mark as optional in the plan. |
| A5 | **Emotion seed data size**: SPEC specifies ≥60 per class per language for distress but doesn't give an explicit count for emotion. | §5.5 | Use "same approach" — aim for ≥30 per emotion label per language (8 labels × 3 languages). Since it's multi-label, some samples can carry multiple labels. Document as synthetic seed. |
| A6 | **Resource TF-IDF retrieval**: SPEC mentions "simple keyword/TF-IDF retrieval over resources_{lang}.json" for companion context. | §5.6 | Build a lightweight TF-IDF index over resource items at startup. For each chat turn, retrieve 1-3 relevant resource snippets based on the user message. Use scikit-learn's TfidfVectorizer. |
| A7 | **Leaflet/OSM map**: SPEC says "optionally a Leaflet/OSM map" for hospitals. | §8 | Include it — add `react-leaflet` + `leaflet` to the frontend. Display hospitals on a small map below the list in the SOS modal. |
| A8 | **Docker-compose**: SPEC says "optional, must work if included". | §3 | Include a basic `docker-compose.yml` with backend + frontend services. Test that it builds and runs. |
| A9 | **Mood summary "insight strings"**: The GET /mood/summary endpoint should return "weekly average, streaks, best/worst day, trend direction, insight strings". | §4 | Generate localized insight strings server-side (e.g., "Your mood has been low for 3 days. Consider talking to someone." in each language). Return them as part of the summary response. |

### 4.2 Technical Risks

| # | Risk | Severity | Mitigation |
|---|------|----------|------------|
| R1 | **IndicBERT model download size & inference time**: IndicBERT is ~500MB+, and torch CPU inference may be slow on resource-constrained machines. | Medium | Pre-compute embeddings during training; cache embeddings during inference; document minimum hardware requirements in README. Provide the rule-based fallback so the app works without the model. |
| R2 | **Seed data quality for ML**: 540+ synthetic samples may not produce a highly accurate classifier. | Medium | Clearly document that this is a synthetic seed dataset for demo purposes. The rule-based fallback ensures safety. README explains how to augment with real/translated data. Model selection prioritizes severe-class recall. |
| R3 | **Overpass API reliability**: Public Overpass servers can be slow or rate-limited. | Medium | Use ≥2 mirror URLs with failover. 10-min in-memory cache with rounded coordinates. Descriptive User-Agent. Clear error messages when unavailable. Helplines always remain visible. |
| R4 | **Romanized Hindi/Kannada detection**: Hinglish and Kanglish are hard to distinguish from English or each other reliably. | Medium | Use user's selected language as the default. Message-level detection is a best-effort override. Combine langdetect/fastText with keyword heuristics for romanized Indic scripts. Test edge cases. |
| R5 | **Fernet encryption performance**: Encrypting/decrypting every chat message may add latency. | Low | Fernet is fast for small payloads (< 10KB). No issue expected for message-length strings. Monitor in development. |
| R6 | **Crisis false positives**: Prioritizing recall means more false alarms. | Low (by design) | Acceptable per SPEC — "tolerate false alarms, never miss obvious crisis phrases." The SOS modal is dismissible ("I'm okay for now"). |
| R7 | **GEMINI_API_KEY missing or quota exceeded**: The app must work without a key. | Medium | Comprehensive fallback reply bank (≥8 variants × emotion × level × language). Log which mode is active. /health exposes LLM status. Tested explicitly in Phase 6. |

### 4.3 Safety Considerations

| # | Consideration | Implementation |
|---|--------------|----------------|
| S1 | Crisis detection runs BEFORE any LLM call | `companion.py` step 1: crisis check is the first operation after input validation and language detection. |
| S2 | Crisis response is never LLM-generated | Pre-written localized messages in `fallback_replies.json` (crisis section). LLM is not called when crisis is triggered. |
| S3 | App never diagnoses, never recommends medication | System prompt explicitly prohibits this. Screening results use neutral language ("This score suggests…" not "You have…"). |
| S4 | Helpline numbers are ONLY from SPEC section 7 | `helplines.json` is the single source; no other numbers anywhere in code or content. Verified in tests. |
| S5 | No secrets in code or logs | .env only, .env.example template. Logging middleware strips message contents and tokens. .gitignore excludes .env. |
| S6 | User data deletable at any time | DELETE /me/data (keep account) and DELETE /me (delete everything) with ON DELETE CASCADE. Verified by test. |

---

## 5. Environment Variables & External Services

### 5.1 Environment Variables (.env.example)

```bash
# ─── Required ───────────────────────────────────────────────────────
# Gemini API (get from https://aistudio.google.com/apikey)
GEMINI_API_KEY=                     # Optional in dev (app uses fallback replies)
GEMINI_MODEL=gemini-2.0-flash      # Default model; override as needed

# Security
JWT_SECRET=                         # Required. Generate: python -c "import secrets; print(secrets.token_hex(32))"
ENCRYPTION_KEY=                     # Required in production. Fernet key. Generate: python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

# ─── Optional (have sensible defaults) ──────────────────────────────
# Database
DATABASE_URL=sqlite+aiosqlite:///./mann_saathi.db    # Switch to postgresql+asyncpg://... for production

# Server
BACKEND_PORT=8000
CORS_ORIGINS=http://localhost:5173  # Comma-separated allowed origins

# Rate Limiting
RATE_LIMIT_CHAT=30/minute           # Per user
RATE_LIMIT_AUTH=10/minute           # Per IP

# Hospital Finder
OVERPASS_TIMEOUT=10                 # Seconds
HOSPITAL_CACHE_TTL=600              # Seconds (10 min)

# Application
ENVIRONMENT=development             # development | production
LOG_LEVEL=INFO
```

### 5.2 External Services

| Service | Usage | Auth Required | Notes |
|---------|-------|--------------|-------|
| **Google Gemini API** | LLM chat responses, Layer 3 crisis classification | Yes (API key) | Free tier available. App works without it via fallback replies. |
| **Hugging Face Hub** | Download IndicBERT model weights | No (public models) | ~500MB download on first run. Cached locally thereafter. |
| **OpenStreetMap Overpass API** | Hospital/clinic proximity search | No | Public API; must follow usage policy (descriptive User-Agent, no abuse). Rate-limited with caching. |
| **Nominatim (OpenStreetMap)** | Geocoding fallback (city/PIN → coordinates) | No | Public API; strict usage policy (max 1 req/sec, descriptive User-Agent). Rate-limited on our side. |

> [!NOTE]
> No paid services are strictly required. The entire app can run in dev mode with zero API keys — Gemini falls back to template replies, ML falls back to rule-based scoring, and hospitals/Nominatim use public APIs.

---

## Approval Gate

**Phase 0 is complete.** This plan covers:
- ✅ Implementation plan with architecture overview
- ✅ Task lists for all 6 phases (119 tasks total, all pending)
- ✅ Complete folder structure
- ✅ 9 ambiguities identified with resolutions
- ✅ 7 technical risks with mitigations
- ✅ 6 safety considerations
- ✅ All environment variables and external services documented

**Awaiting your approval to begin Phase 1.**

