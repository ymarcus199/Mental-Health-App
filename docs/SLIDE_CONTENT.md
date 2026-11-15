# Mann Saathi (मन साथी / ಮನ್ ಸಾಥಿ) — Presentation Slide Deck Content

This document outlines the complete 14-slide presentation deck for academic defenses and project showcases, including slide headlines, visual layout suggestions, exact data tables, and presenter talking points.

---

### Slide 1: Title & Project Identity
- **Headline**: Mann Saathi: A Privacy-Preserving, Multilingual Digital Mental Health Platform for Indian Higher Education Students
- **Sub-headline**: Bridging the Student Care Gap with Multilingual NLP, Deterministic Safety Shields, and Zero-Retention Privacy
- **Visuals**: Logo, Trilingual badges (*English • हिन्दी • ಕನ್ನಡ*), Screenshot collage (`desktop_1920_en_02_home.png`, `desktop_1920_hi_02_home.png`, `desktop_1920_kn_02_home.png`).
- **Presenter Notes**:
  > *"Respected panel members, today we present Mann Saathi, an intelligent, privacy-first companion platform tailored to the cultural, linguistic, and psychosocial needs of university students across India."*

---

### Slide 2: Problem Statement & Clinical Landscape
- **Headline**: The Higher-Education Mental Health Crisis in India
- **Bullet Points**:
  - **Severe Care Deficit**: Over 150 million Indians require mental healthcare, yet India has fewer than 0.75 psychiatrists per 100,000 population.
  - **Academic Distress Drivers**: Intense examination pressure, fear of failure, financial stress, career uncertainty, and social comparison.
  - **Stigma & Fear of Judgment**: Up to 80% of suffering students avoid on-campus counseling centers due to fear of academic or parental disclosure.
  - **Linguistic Exclusion**: Existing digital mental health apps are predominantly English-only, alienating students who express emotional vulnerability in their mother tongues.
- **Presenter Notes**:
  > *"College students often struggle silently. When they do express distress, they switch naturally between vernacular tongues and code-mixed scripts. We set out to build a safe, anonymous, and culturally resonant first-line support system."*

---

### Slide 3: Ethical Boundaries & System Categorization
- **Headline**: Foundational Ethics: Support Tool, NOT a Medical Device
- **Core Principle**: AI must support, triage, and refer — NEVER replace human clinicians or autonomously diagnose.
- **Four Non-Negotiable Tenets**:
  1. **Zero Autonomous Diagnoses**: No psychiatric labeling (e.g., "You have Major Depressive Disorder"). Validated screening tools (PHQ-9, GAD-7) yield severity score tiers, not medical diagnoses.
  2. **Deterministic Crisis Interception**: Generative AI models are strictly blocked from generating emergency medical or self-harm advice.
  3. **Verified National Helplines Only**: Direct routing to Government of India 24/7 helplines (Tele-MANAS, KIRAN, NIMHANS).
  4. **Absolute User Sovereignty**: Zero tracking cookies, encrypted storage at rest, and one-click hard erasure of all personal records.
- **Presenter Notes**:
  > *"We reject the irresponsible hype of 'AI therapists'. In digital mental health, safety is paramount. Mann Saathi acts as a triage, coping, and navigational companion that connects students to professional human care."*

---

### Slide 4: System Architecture & Data Flow
- **Headline**: 3-Tier Multi-Modal Architecture
- **Diagram**:
```
┌─────────────────────────────────────────────────────────────┐
│                   FRONTEND (React 18 + TS)                  │
│  Tailwind CSS • react-i18next • Leaflet Map • Recharts       │
│  Responsive Viewports: 360px Mobile / 768px Tablet / 1920px │
└──────────────────────────────┬──────────────────────────────┘
                               │ JSON REST API (JWT)
┌──────────────────────────────▼──────────────────────────────┐
│                    BACKEND (FastAPI + Python)               │
│  Layer 1: Deterministic Crisis Shield (Root Stem Matcher)   │
│  Layer 2: ML Distress Classifier (IndicBERT / TF-IDF)       │
│  Layer 3: Gemini 2.5 Flash Companion (CBT Prompt Guard)     │
│  Layer 4: Overpass OSM Multi-Mirror Geolocation Service     │
└──────────────────────────────┬──────────────────────────────┘
                               │ Fernet Symmetric Cipher (AES-128-CBC)
┌──────────────────────────────▼──────────────────────────────┐
│                     DATABASE (SQLite / WAL)                 │
│  Encrypted Content Fields (Journals, Chats, Mood Notes)     │
│  Argon2id Password Hashing • Zero-Retention Cascade Purge   │
└─────────────────────────────────────────────────────────────┘
```
- **Presenter Notes**:
  > *"Our full-stack architecture pairs a high-performance React 18 TypeScript frontend with a secure FastAPI backend. Every layer is decoupled, rate-limited, and hardened against failure."*

---

### Slide 5: Cross-Lingual Representation for Code-Mixed Indian Text
- **Headline**: Overcoming Script Fragmentation in Indic NLP
- **The Challenge**: Indian students write in English, formal Devanagari/Kannada, and Romanized vernacular ("Hinglish" / "Kanglish").
  - *Standard BERT/RoBERTa*: Tokenizes Indic scripts into fragmented `[UNK]` tokens.
- **Our Multi-Tier Strategy**:
  - **IndicBERT (AI4Bharat)** & **MuRIL (Google Research)**: Pre-trained across 22 Indic languages and transliterated vernacular text.
  - **Sub-Phrase Morphological Root Extraction**: Matches inflected expressions (*"mar ja"*, *"saayalu"*, *"khatam kar"*, *"jeeva bidi"*) rather than fragile literal strings.
  - **Compound Context Validation**: Distinguishes true self-harm intent (*"sab khatam"* / *"zindagi khatam"*) from casual everyday idioms (*"battery khatam"*).

---

### Slide 6: Model Comparison & Benchmark Results
- **Headline**: Empirical Evaluation of 5 Distress Detection Architectures
- **Performance Scorecard**:

| Model | Architecture | Accuracy | Macro F1 | Severe Recall | Severe Precision | Severe F1 | Overfit Gap |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **Logistic Regression** | Classical ML (TF-IDF) | **1.000** | **1.000** | **1.000** | 1.000 | 1.000 | +0.000 |
| **Linear SVM** | Classical ML (TF-IDF) | **1.000** | **1.000** | **1.000** | 1.000 | 1.000 | +0.000 |
| **Random Forest** | Ensemble Tree | **1.000** | **1.000** | **1.000** | 1.000 | 1.000 | +0.000 |
| **TextCNN (1D CNN)** | Deep Learning (PyTorch) | 0.991 | 0.991 | **0.972** | 1.000 | 0.986 | +0.009 |
| **BiLSTM** | Deep Learning (PyTorch) | 0.991 | 0.991 | **0.972** | 1.000 | 0.986 | +0.009 |

- **Key Takeaways**:
  - **Recall on Severe Distress is the primary metric**: Missing a suicidal student is catastrophic; false alarms are safely handled.
  - **Why Classical Models Excel**: High-density feature representations on moderate-scale data allow linear classifiers to generalize without deep parameter overfitting, executing in under $0.05$ ms on standard CPU.

---

### Slide 7: Deterministic Crisis Shield & Red Team Audit
- **Headline**: 704-Sentence Adversarial Red Team Evaluation
- **Evaluation Dataset**: 704 test cases (354 crisis + 350 non-crisis) spanning 5 language representations:
  - English (`en`), Hindi Devanagari (`hi_dev`), Hindi Romanized (`hi_rom`), Kannada Script (`kn_script`), Kannada Romanized (`kn_rom`).
- **Audit Metrics**:
  - **Crisis Detection Recall**: **100.0%** (354 / 354 crisis inputs intercepted; 0 misses)
  - **False Alarm Rate**: **0.0%** (0 / 350 benign stress sentences falsely triggered)
- **Authorized Helpline Directory (Strictly Enforced)**:
  - **Tele-MANAS**: `14416` / `1-800-891-4416` (24/7 National)
  - **KIRAN**: `1800-599-0019` (Govt. of India)
  - **NIMHANS**: `080-46110007` (National Institute)
  - **iCall**: `9152987821` (TISS)
  - **Vandrevala Foundation**: `9999 666 555` (24/7 Free Counseling)
  - **Emergency**: `112`

---

### Slide 8: Standardized Clinical Screening & Coping Tools
- **Headline**: Evidence-Based Psychometric Tools & Interventions
- **Screening Modules**:
  - **PHQ-9 (Patient Health Questionnaire-9)**: Evaluates depressive symptom severity over a 2-week window. Question 9 explicitly triggers crisis routing if suicidal ideation is flagged.
  - **GAD-7 (Generalized Anxiety Disorder-7)**: Evaluates anxiety symptom severity.
- **Psychoeducational Coping Exercises**:
  - **Interactive Box Breathing (Sama Vritti)**: Visual 4-4-4-4 pacing guide for acute physiological down-regulation.
  - **Guided Cognitive Journaling**: Structured prompts to deconstruct cognitive distortions (e.g., catastrophizing, black-and-white thinking).

---

### Slide 9: Privacy Architecture & Cryptography at Rest
- **Headline**: Cryptographic Privacy by Design
- **Key Security Implementations**:
  - **Fernet Symmetric Cipher (AES-128-CBC + HMAC-SHA256)**: All user thoughts, journal entries, mood notes, and chat transcripts are stored exclusively as ciphertext (`gAAAAA...`).
  - **Argon2id Password Hashing**: State-of-the-art protection against GPU brute-forcing.
  - **Zero-Retention Hard Wipe**:
    - `DELETE /api/me/data`: Wipes all logs, notes, journals, and chats leaving **0 residual rows**.
    - `DELETE /api/me`: Cascades complete eradication of user record and authentication credentials.
  - **Encrypted Data Portability**: Instant one-click JSON export.

---

### Slide 10: Localized Emergency Routing & Failover
- **Headline**: Resilient Nearby Healthcare Facility Locator
- **OpenStreetMap Overpass Integration**:
  - Queries `amenity=hospital`, `healthcare=psychiatrist`, and psychiatric clinics within a 5 km to 25 km radius.
  - Calculates Haversine spherical distance and produces direct phone links.
- **Triple-Mirror Failover Strategy**:
  - Automatic sequential failover across 3 geographically independent Overpass servers (`overpass-api.de` $\rightarrow$ `overpass.private.coffee` $\rightarrow$ `overpass.kumi.systems`).
  - 8-second circuit-breaker timeout prevents UI hangs during network congestion.

---

### Slide 11: Trilingual Responsive User Experience
- **Headline**: Fluid Design from Mobile Handset to 4K Desktop
- **Responsive Architecture**:
  - **Desktop ($\ge 1024$px)**: Ergonomic left sidebar navigation, max-width 1400px canvas with comfortable breathing room.
  - **Tablet ($768$px – $1023$px)**: 2-column adaptive layout.
  - **Mobile ($< 768$px)**: Compact single-column card layout with sticky thumb-accessible bottom navigation bar.
- **Typography & Localization**:
  - Integrated Google **Noto Sans** fonts to guarantee zero "tofu" boxes in Devanagari and Kannada scripts.
  - 186 synchronized translation keys with 100% key parity across English, Hindi, and Kannada.

---

### Slide 12: Independent QA & Test Verification
- **Headline**: Comprehensive Automated Verification
- **Test Results**:
  - **Backend Pytest**: **117 / 117 Passed** (including 21 crisis tests, 704 red-team benchmark sentences, and 4 model safety/fallback tests).
  - **Frontend Vitest**: **31 / 31 Passed** across 11 test suites.
  - **E2E Playwright**: **100% Passed across 4 Viewports** (Mobile 360px, Tablet 768px, Desktop 1280px, Large Desktop 1920px).
  - **Static Linters**: `ruff` (Clean), `mypy` (Clean, 50 files), `eslint` (0 errors), `tsc` (0 errors).
  - **Preflight Verification**: `.\scripts\preflight_check.ps1` confirms all services, secrets, and helplines are green.

---

### Slide 13: Honest Disclosures & Academic Limitations
- **Headline**: Transparent Scientific Limitations
- **Current Limitations**:
  1. **Synthetic Training Corpus**: Models evaluated on synthetic student data; real-world clinical transcripts will introduce greater lexical noise.
  2. **Translation Review Status**: Vernacular translations carry `"needs_native_review"` pending formal review by native-speaker psychiatrists.
  3. **Overpass Network Dependence**: Real-time hospital queries require active internet; offline users rely on cached national toll-free helplines.
- **Future Roadmap**:
  - Campus counseling center pilot testing with Institutional Review Board (IRB) ethics clearance.
  - Voice-based vernacular interaction for students with low literacy or motor impairments.

---

### Slide 14: Conclusion & Committee Q&A
- **Headline**: Mann Saathi — A Compassionate, Safe, and Private Companion
- **Summary**:
  - Prioritizes **student safety** above generative model autonomy.
  - Delivers **100% crisis recall** across 5 Indian language representations.
  - Enforces **cryptographic data privacy** and zero-retention deletion.
- **Live System Links**:
  - Web Application: `http://127.0.0.1:5173`
  - OpenAPI Specification: `http://127.0.0.1:8000/docs`
- **Thank you! We welcome questions from the evaluation committee.**

