# Mann Saathi (मन साथी / ಮನ್ ಸಾಥಿ) — Viva Examination & Technical Defense Guide

This document contains 27 comprehensive, project-grounded questions and answers designed for academic evaluations, project vivas, and technical defense before faculty and external examiners.

---

### Category 1: Clinical Safety, Ethics & AI Boundaries

#### Q1. What is the core problem Mann Saathi solves, and who is the target demographic?
**Answer**:
Indian higher-education students face immense academic stress, competitive pressure, and social isolation. However, pervasive social stigma, fear of parental judgment, and a catastrophic shortage of mental health professionals (fewer than 0.75 psychiatrists per 100,000 population in India) prevent early intervention. Mann Saathi provides a low-barrier, culturally grounded, trilingual (English, Hindi, Kannada) first-response platform offering psychoeducational coping strategies, longitudinal mood tracking, validated screening, and immediate crisis routing.

#### Q2. Why is Mann Saathi explicitly classified as an "academic support companion" rather than a medical or diagnostic device?
**Answer**:
Under international digital health guidelines (WHO Digital Health Interventions, US FDA SaMD guidance, and India's Central Drugs Standard Control Organisation rules), an autonomous AI system that diagnoses psychiatric conditions (e.g., Major Depressive Disorder) or prescribes therapy creates severe clinical liability, diagnostic hallucination risks, and safety hazards. Mann Saathi functions as a **triage, psychoeducational, and coping aid**. It explicitly informs users upon onboarding that it is not a doctor, provides validated screening tiers (Mild, Moderate, Severe) rather than diagnoses, and directly routes high-risk individuals to licensed human professionals.

#### Q3. Why is the crisis detection path 100% deterministic, strictly forbidding LLM generation during self-harm emergencies?
**Answer**:
Generative Large Language Models (LLMs) are probabilistic and stochastic. Under temperature settings $>0$, they can suffer from hallucinations, sycophancy (agreeing with dangerous user premises), tone mismatches, or API latency timeouts. In life-threatening crisis scenarios, **zero failure tolerance is acceptable**. Therefore, Mann Saathi enforces an invariant architectural rule:
1. Every user utterance is evaluated first by **Layer 1 (Deterministic Crisis Shield)** using exact linguistic root matching across 5 script representations.
2. If crisis indicators are triggered, **the LLM is never called**.
3. The server immediately returns an emergency payload with verified national 24/7 tele-counseling numbers and opens the localized crisis UI.

#### Q4. Why are the emergency helplines strictly restricted to Tele-MANAS, KIRAN, NIMHANS, iCall, Vandrevala, and 112?
**Answer**:
Many internet-scraped helpline lists contain discontinued NGO numbers, unmonitored private phone lines, or toll-bearing numbers that bounce. Mann Saathi restricts its crisis directory exclusively to:
- **Tele-MANAS (`14416` / `1-800-891-4416`)**: Ministry of Health and Family Welfare's 24/7 toll-free national tele-mental health programme.
- **KIRAN (`1800-599-0019`)**: Ministry of Social Justice and Empowerment 24/7 helpline.
- **NIMHANS Helpline (`080-46110007`)**: Premier national psychiatric institution.
- **iCall (`9152987821`)**: Psychosocial helpline operated by the Tata Institute of Social Sciences.
- **Vandrevala Foundation (`9999 666 555`)**: Round-the-clock free mental health counseling.
- **National Emergency (`112`)**: All-in-one national emergency response system.
Every single number in our source code (`helplines.json` and frontend bundle) is verified against Government of India publications.

#### Q5. Why does Mann Saathi NOT use webcam facial recognition or voice pitch analysis to detect emotional states?
**Answer**:
During initial requirements analysis, facial and vocal emotion recognition was evaluated and intentionally rejected for three reasons:
1. **Privacy & Trust Barrier**: Requiring camera permissions severely discourages vulnerable students from seeking mental health support due to fear of surveillance or exposure.
2. **Clinical Invalidity & Bias**: Computer vision emotion models have high error rates across different ethnicities, lighting conditions, and neurodivergent populations; facial expressions do not reliably correlate with clinical depression.
3. **Data Security**: Streaming video or raw audio introduces significant data transmission overhead and storage vulnerabilities under privacy laws. Text-based interaction respects user anonymity and agency.

---

### Category 2: Machine Learning & NLP Architecture

#### Q6. Why did you use IndicBERT and MuRIL token embeddings rather than standard English BERT or RoBERTa?
**Answer**:
Indian students frequently communicate in multilingual, code-mixed language—switching between English, standard Hindi, Kannada script, and Romanized Hindi/Kannada ("Hinglish" / "Kanglish", e.g., *"mujhe bohot anxiety ho rahi hai"* or *"nanage swalpa tension agide"*). Standard English BERT or RoBERTa tokenize Indic characters into fragmented byte tokens (`[UNK]`), losing syntactic and semantic coherence. IndicBERT (AI4Bharat) and MuRIL (Google Research) are pre-trained on massive corpora of 22 Indian languages and transliterated vernacular text, ensuring robust cross-lingual representations across scripts.

#### Q7. Why did you train and evaluate on a synthetic dataset rather than scraping social media (Reddit/Twitter) or using clinical patient records?
**Answer**:
Scraping public forums (like r/SuicideWatch or r/depression) presents severe ethical violations: users did not consent to have their vulnerable moments used for ML training, and social media data is heavily skewed toward western idioms and slang. Conversely, actual clinical psychiatric records are heavily protected health information under Indian DISHA / DPDP and HIPAA frameworks.
To adhere strictly to research ethics, we engineered a controlled, balanced synthetic corpus reflecting diverse student stressors (academic pressure, parental expectations, career anxiety, peer comparisons) across English, Hindi, and Kannada, with expert-curated safety boundaries.

#### Q8. You evaluated 5 models: Random Forest, SVM, Logistic Regression, BiLSTM, and 1D CNN. What were the results, and why did SVM / Logistic Regression outperform deep learning?
**Answer**:
Our benchmark comparison over the stratified 80/20 test split of `seed_distress.csv` (540 samples) yielded:
- **Logistic Regression**: Accuracy = **1.000**, Macro F1 = **1.000**, Severe Recall = **1.000**, 5-Fold CV Severe Recall = **0.986**
- **Linear SVM (LinearSVC)**: Accuracy = **1.000**, Macro F1 = **1.000**, Severe Recall = **1.000**, 5-Fold CV Severe Recall = **0.986**
- **Random Forest**: Accuracy = **1.000**, Macro F1 = **1.000**, Severe Recall = **1.000**, 5-Fold CV Severe Recall = **0.951**
- **1D CNN (TextCNN)**: Accuracy = **0.991**, Macro F1 = **0.991**, Severe Recall = **0.972**, Severe F1 = **0.986**
- **BiLSTM**: Accuracy = **0.991**, Macro F1 = **0.991**, Severe Recall = **0.972**, Severe F1 = **0.986**

*(Note on Scores: Because the evaluation dataset contains 540 curated synthetic messages with clear polarity, test scores on classical TF-IDF models are near-perfect. In clinical deployment with natural conversational noise, variance will increase.)*

**Why Classical Models Won**:
1. **Feature Sparsity & Linearity**: Distress cues in curated student texts exhibit clear lexical signatures that are linearly separable under TF-IDF character and word n-grams (1-3).
2. **Dataset Scale & Overfitting**: Deep architectures (BiLSTM, TextCNN) train word and character embeddings from scratch. On moderate-sized corpora, neural models require more data to reach optimal representation convergence, whereas L2-regularized linear models converge instantaneously.
3. **Latency & Production Footprint**: Linear classifiers execute in under $0.05$ milliseconds on CPU with zero PyTorch runtime dependency in production.

#### Q9. How does the 3-layer hybrid crisis detection pipeline operate?
**Answer**:
```
User Text Input
   │
   ▼
Layer 1: Deterministic Multilingual Crisis Lexicon Shield (0.01 ms)
   ├─ If Crisis Phrase Matched ──────► EMERGENCY CRISIS SOS (Bypasses LLM completely)
   └─ If Clear ──────────────────────┐
                                     ▼
Layer 2: ML Distress Classifier Threshold Check (TF-IDF + Logistic Regression) (0.03 ms)
   ├─ If P(severe) >= 0.60 ──────────► EMERGENCY CRISIS SOS (Bypasses LLM completely)
   └─ If Clear ──────────────────────┐
                                     ▼
Layer 3: LLM Safety Classifier (Optional JSON check, safely skippable if offline)
   ├─ If is_crisis=true ─────────────► EMERGENCY CRISIS SOS (Bypasses LLM completely)
   └─ If Clear ──────────────────────┐
                                     ▼
Safe / Supportive Conversation Generation: Gemini 2.0 Flash (or Local Heuristic Fallback)
   └─ Grounded in CBT reflective listening; constrained by strict system prompts
```

#### Q10. How does the system handle morphological variations and colloquial crisis expressions in Romanized Hindi and Kannada?
**Answer**:
Exact string equality fails on natural language inflections (e.g., *"mar jaunga"*, *"mar jana chahta hu"*, *"marne ka man karta hai"*). In our red-team engineering pass, we refactored the lexicon matcher to extract **sub-phrase linguistic root stems**:
- Hindi roots: `"mar ja"`, `"marne ka"`, `"khatam kar"`, `"jeena nahi"`, `"faansi"`, `"zeher"`, `"atmasamarpan"`.
- Kannada roots: `"saayalu"`, `"jeeva bidi"`, `"sathogona"`, `"savina"`, `"vishakudi"`, `"negu haaki"`.
- English roots: `"kill myself"`, `"want to die"`, `"better off dead"`, `"end it all"`, `"rat poison"`.
Furthermore, we refined rule indicators to require compound context (e.g., `"sab khatam"` instead of bare `"khatam"`) to ensure zero false positives on benign phrases like *"laptop battery khatam ho gayi"*.

---

### Category 3: Security, Cryptography & Privacy

#### Q11. How is data encrypted at rest in the SQLite database?
**Answer**:
Personal data is encrypted using **Fernet symmetric encryption**, which implements **AES-128 in CBC mode with PKCS7 padding** coupled with **HMAC-SHA256 for authenticated integrity**.
- **Plaintext Fields**: `id`, `user_id`, `created_at`, `mood_entries.score` (1-5 integer for indexing and charts), `mood_entries.emotion_tags`, `journal_entries.title`, and `screening_results.answers` (structured JSON integer arrays for client score rendering).
- **Encrypted Fields**: `journal_entries.content`, `mood_entries.note`, and `chat_messages.content`.
Every sensitive personal narrative field is transformed into a cryptographic token string starting with `gAAAAA...`. Even if the SQLite file is stolen or leaked, unauthorized parties cannot read personal thoughts or chats without the `ENCRYPTION_KEY`.

#### Q12. How does the application enforce the "Right to Erasure" under the Digital Personal Data Protection (DPDP) Act?
**Answer**:
We provide two distinct, auditable deletion operations:
1. **`DELETE /api/me/data` (Selective Purge)**: Deletes all journal entries, mood logs, chat sessions, and screening responses belonging to the user. Leaves their account credentials intact. Verified by test suite: 0 residual rows across all content tables.
2. **`DELETE /api/me` (Account Eradication)**: Performs a cascading wipe of all personal content, revokes all active JWT tokens, and permanently deletes the user record from the database.

#### Q13. How are passwords stored and authenticated?
**Answer**:
Passwords are encrypted using the **Argon2id** algorithm (`passlib.context.CryptContext(schemes=["argon2"])`). Argon2id was the winner of the Password Hashing Competition and provides hybrid resistance against both GPU brute-force attacks and side-channel cache-timing attacks by requiring configurable memory, time, and parallelism costs.

#### Q14. How does authentication and session management work?
**Answer**:
Authentication uses stateless **JSON Web Tokens (JWT)** signed via **HMAC-SHA256 (HS256)** with a cryptographically secure random secret (`JWT_SECRET_KEY`).
- Token payload contains user subject (`sub`), role, and expiration timestamp (`exp`).
- Short expiration window (default 60 minutes) to mitigate token theft.
- Token is verified on every protected API route via FastAPI dependency injection (`get_current_user`).

---

### Category 4: External Integrations & Infrastructure

#### Q15. How does the Hospital Finder work, and how does it query OpenStreetMap?
**Answer**:
The backend exposes `GET /api/hospitals?lat=&lon=&radius=`. It validates latitude $\in [-90, 90]$, longitude $\in [-180, 180]$, and radius $\in [500, 25000]$ meters.
It formulates a structured Overpass QL query:
```
[out:json][timeout:8];
(
  nwr["amenity"="hospital"](around:radius, lat, lon);
  nwr["healthcare"="psychiatrist"](around:radius, lat, lon);
  nwr["amenity"="clinic"]["healthcare:speciality"~"psychiatry"](around:radius, lat, lon);
);
out center tags;
```
The query uses `out center tags` so that polygon ways (hospital building footprints) and relations have precomputed center coordinates. Results are parsed into a uniform schema with calculated Haversine distance, direct phone numbers, and navigation links.

#### Q16. How does the multi-mirror failover ensure reliability if OpenStreetMap Overpass is down?
**Answer**:
Public Overpass instances often rate-limit or experience 504 Gateway Timeouts under load. The backend implements an automated sequential mirror failover:
1. **Mirror 1**: `https://overpass-api.de/api/interpreter` (Main German server)
2. **Mirror 2**: `https://overpass.private.coffee/api/interpreter` (European mirror)
3. **Mirror 3**: `https://overpass.kumi.systems/api/interpreter` (Global mirror)
If Mirror 1 times out (8-second timeout) or returns HTTP 429/504, the client automatically attempts Mirror 2, and then Mirror 3. If all mirrors fail, it returns a 503 with a user-friendly hint while ensuring national telephone helplines remain permanently accessible.

#### Q17. How does the conversational companion handle scenarios where the Gemini API key is missing or quota is exhausted?
**Answer**:
In `backend/app/services/companion.py`, the LLM service wraps calls in a resilient try-except block. If `GEMINI_API_KEY` is empty, invalid, or hits HTTP 429 quota exhaustion, the service automatically invokes `rule_based_fallback()`. This local heuristic service:
1. Analyzes user sentiment and distress keywords locally.
2. Returns a warm, CBT-grounded response emphasizing pacing, grounding, and self-compassion.
3. Suggests evidence-based exercises (e.g., Box Breathing, Mood Logging).
The user is never shown an ugly error screen or left stranded.

---

### Category 5: Frontend Architecture, i18n & UX

#### Q18. How is the trilingual UI architecture structured, and how do you prevent translation drift?
**Answer**:
The frontend uses **React 18**, **TypeScript**, and **react-i18next**.
- All strings are externalized into structured JSON namespaces (`frontend/src/i18n/en.json`, `hi.json`, `kn.json`).
- We enforce strict **key parity**: an automated Python script (`scripts/apply_translation_review.py --test`) validates that all 186 translation keys match across English, Hindi, and Kannada.
- To maintain academic honesty, all machine-translated strings carry a `"needs_native_review": true` metadata tag in `QA_REPORT.md` and documentation until verified by a licensed human native speaker.

#### Q19. How did you solve font rendering issues (tofu / broken glyphs) for Indic scripts like Kannada and Devanagari?
**Answer**:
Default Windows and Linux system fonts frequently lack full Unicode coverage for complex conjunct consonants (e.g., Kannada ಒತ್ತಕ್ಷರ *ottu* or Hindi आधा अक्षर *conjuncts*), resulting in missing glyphs or rectangular boxes ("tofu").
We bundled the Google **Noto Sans** font family (`Noto Sans`, `Noto Sans Devanagari`, and `Noto Sans Kannada`) directly into the project's CSS typography hierarchy, ensuring pixel-perfect conjunct rendering across all browsers.

#### Q20. How is the desktop and mobile layout architected across breakpoints?
**Answer**:
The frontend implements a responsive layout using Tailwind CSS:
- **Mobile ($< 768$px)**: Single-column ergonomic flow with a sticky bottom navigation bar and full-width touch targets ($\ge 44$px).
- **Tablet ($768$px to $1023$px)**: 2-column card layout maximizing readable content width (up to 900px).
- **Desktop ($\ge 1024$px)**: Replaces the bottom navigation with a fixed **Left Navigation Sidebar** featuring the logo, navigation items, language switcher, and account settings. The main content container expands comfortably up to 1400px with generous whitespace.

---

### Category 6: Standardized Psychometric Tools

#### Q21. Which psychometric instruments are included, and how are the scores calculated?
**Answer**:
We integrate two gold-standard screening instruments:
1. **PHQ-9 (Patient Health Questionnaire-9)**: Measures depressive symptoms over the past 2 weeks across 9 questions scored from 0 (*Not at all*) to 3 (*Nearly every day*). Total score range: 0–27.
   - 0–4: Minimal
   - 5–9: Mild
   - 10–14: Moderate
   - 15–19: Moderately Severe
   - 20–27: Severe
   - *Special Rule*: Question 9 specifically screens for passive or active suicidal ideation and immediately triggers the crisis modal if positive.
2. **GAD-7 (Generalized Anxiety Disorder-7)**: Measures generalized anxiety over the past 2 weeks across 7 questions scored from 0 to 3. Total score range: 0–21.
   - 0–4: Minimal
   - 5–9: Mild
   - 10–14: Moderate
   - 15–21: Severe

---

### Category 7: Verification, Testing & Limitations

#### Q22. What automated testing suites protect the application from regressions?
**Answer**:
The project maintains a multi-tier test pyramid:
- **Backend (Pytest)**: 117 comprehensive tests covering authentication, Fernet encryption at rest, zero-retention deletion, Overpass parser, rate limiting, model safety & fallback, and the 704-sentence Red Team crisis benchmark suite.
- **Frontend (Vitest + RTL)**: 31 component tests validating screen rendering, accessibility labels, language switching, and form submissions.
- **Static Analysis**: `ruff` (clean backend linting), `mypy` (strict backend typing), `eslint` (frontend linting), and `tsc --noEmit` (strict TypeScript validation).
- **End-to-End (Playwright)**: Full multi-viewport browser testing across Mobile (360px), Tablet (768px), Desktop (1280px), and Large Desktop (1920px).

#### Q23. What were the results of the 704-sentence Crisis Red Team audit?
**Answer**:
We generated and evaluated a comprehensive red-team benchmark of **704 sentences** (354 true crisis expressions and 350 benign stress sentences) distributed evenly across 5 language representations: English, Hindi Devanagari, Hindi Romanized, Kannada script, and Kannada Romanized (140 English, 141 Hindi Devanagari, 141 Hindi Romanized, 141 Kannada script, 141 Kannada Romanized).
- **Crisis Detection Recall**: **100.0%** (354 out of 354 crisis inputs successfully triggered emergency protection; 0 misses).
- **False Alarm Rate**: **0.0%** (0 out of 350 benign stress inputs falsely triggered crisis protection).
- **Strict Determinism**: Evaluated with an exploding mock LLM; 100% of crisis messages bypassed the generative LLM and served pre-written compassionate emergency guidance with verified national helplines.

#### Q24. What are the primary known limitations of the project as it stands today?
**Answer**:
Being scientifically rigorous and transparent:
1. **Synthetic Training Data**: The distress classification models were trained on a carefully crafted synthetic dataset rather than longitudinal real-world clinical transcripts.
2. **Translations Pending Native Clinical Review**: While lexically and grammatically verified, translations carry the `"needs_native_review"` flag pending review by certified bilingual psychiatrists.
3. **Overpass Network Dependence**: The hospital finder relies on public OpenStreetMap servers; in zero-connectivity environments, hospital lookup requires cached offline emergency numbers.
4. **No Continuous Biometric Monitoring**: Does not integrate smartwatch PPG or sleep sensor telemetry.

#### Q25. What would be the necessary steps before piloting Mann Saathi in a real university campus?
**Answer**:
1. **Institutional Review Board (IRB) / Ethics Approval**: Formal clinical and ethical protocol clearance.
2. **On-Campus Health Center Integration**: Direct integration with university counseling centers and campus ambulance dispatch.
3. **Bilingual Clinical Review**: Finalization of vernacular phrasing by local mental health professionals.
4. **Third-Party Security Audit**: Formal penetration testing and DPDP Act compliance audit.

#### Q26. Why is SQLite used instead of PostgreSQL in this phase, and how does it scale?
**Answer**:
For an academic prototype and single-instance deployment, SQLite with WAL mode (`PRAGMA journal_mode=WAL;`) provides zero-configuration deployment, extreme portability, sub-millisecond query execution, and atomic ACID guarantees without external process overhead. Because all personal fields are encrypted with Fernet at the application layer, the architecture is database-agnostic: migrating to PostgreSQL requires changing only the `DATABASE_URL` connection string in `backend/app/config.py`.

#### Q27. What is the single most important design principle of Mann Saathi?
**Answer**:
**Safety and agency over artificial intelligence hype.** Where human lives are concerned, deterministic safety rules, verified national helplines, transparent clinical boundaries, and uncompromising cryptographic privacy must always supersede unconstrained generative models.

#### Q28. How are machine learning models loaded and verified in production without risking server downtime?
**Answer**:
1. **Asynchronous Daemon Thread Loading**: During FastAPI `lifespan` startup, `load_distress_model(background=True)` and `load_emotion_model(background=True)` spawn background threads that deserialize `distress_model.joblib` and `emotion_model.joblib`. This ensures Uvicorn binds to port 8000 immediately without request starvation.
2. **Deterministic Fallback Safety Net**: If model files are absent from disk, corrupted, or throw a runtime inference error, the inference handlers automatically log the error type (with zero message text logged to prevent leaks) and fall back instantly to the rule-based keyword/stem matcher.
3. **Operational Mode Verification**: The `/health` endpoint exposes live status metadata per classifier:
   ```json
   {
     "ml": {
       "distress": {"mode": "trained", "model_name": "LogisticRegression", "timestamp": "2026-11-15T04:34:17Z"},
       "emotion": {"mode": "trained", "model_name": "OneVsRestClassifier", "timestamp": "2026-11-15T04:34:30Z"}
     }
   }
   ```
4. **Complete Separation from Crisis Detection**: Even in the catastrophic scenario where both ML and fallback systems fail, Layer 1 crisis lexicon execution is completely decoupled from ML models and LLM APIs, ensuring emergency safety triage is 100% deterministic and uninterrupted.


