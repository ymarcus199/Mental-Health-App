# Mann Saathi — Final Presentation & Viva Readiness Checklist

This document provides the definitive pre-flight protocol, launch sequence, and human-in-the-loop sign-off tasks before presenting **Mann Saathi** to project evaluators, college guides, or examination committees.

---

## Part A: Exact Order to Start the App Before a Presentation

Follow these steps in exact order 10–15 minutes before your scheduled presentation:

1. **Stop Lingering Zombie Processes**:
   Ensure no older Uvicorn or Vite processes hold ports 8000 or 5173:
   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts\stop_app.ps1
   ```

2. **(Optional) Seed Clean Demo Account Data**:
   Populate fresh synthetic mood trends, journal reflections, and chat history for the demo student:
   ```powershell
   .\backend\.venv\Scripts\python.exe scripts\seed_demo_data.py
   ```
   *Credentials created: `student@demo.edu` / `DemoStudent2026!`.*

3. **Launch Backend and Frontend Services**:
   Start both application servers in the background with automatic health monitoring:
   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts\start_app.ps1
   ```
   *(Alternatively, run backend via `.\run_backend.ps1` and frontend via `.\run_frontend.ps1` in separate terminal tabs).*

4. **Execute the Automated Preflight Diagnostics**:
   Verify end-to-end service health, database connectivity, and helpline consistency:
   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts\preflight_check.ps1
   ```
   *Confirm the final output reports: `PREFLIGHT RESULT: READY FOR DEMO!`.*

5. **Open Presentation Browser Window**:
   Open Google Chrome or Microsoft Edge at `http://127.0.0.1:5173`.
   - Set zoom level to **100%**.
   - Press `F11` for clean full-screen kiosk presentation if desired.

6. **Warm Up Typography and Caches**:
   Toggle language switcher from **English** $\rightarrow$ **हिंदी** $\rightarrow$ **ಕನ್ನಡ** to ensure bundled Noto Sans fonts and translation bundles are warmed up in local storage.

---

## Part B: Pre-Presentation Mode Verification & Contingency Protocols

### 1. Confirming Classifier Trained Mode
Before presenting, open a terminal or browser and inspect `http://127.0.0.1:8000/api/health`:
```powershell
(Invoke-RestMethod http://127.0.0.1:8000/api/health).ml
```
**Expected Response**:
```json
{
  "distress": {
    "mode": "trained",
    "model_name": "LogisticRegression"
  },
  "emotion": {
    "mode": "trained",
    "model_name": "OneVsRestClassifier"
  },
  "distress_mode": "trained-model (LogisticRegression)",
  "emotion_mode": "trained-model (OneVsRestClassifier)"
}
```

### 2. What to Do If `/health` Shows `rule-based` Mode
If a server was started on a fresh clone where model weights were not yet trained or were excluded:
- **Option A (Retrain On-the-Fly — Takes ~15 Seconds Total)**:
  Run the two self-contained training scripts in `backend/`:
  ```powershell
  cd "D:\MINI PROJECT 11\backend"
  .\.venv\Scripts\python.exe ml/train_distress.py   # ~5.4 seconds (evaluates 3 models, saves LogisticRegression)
  .\.venv\Scripts\python.exe ml/train_emotion.py    # ~9.2 seconds (trains OneVsRest emotion classifier)
  ```
- **Option B (Instant Restore from Private Backup — Takes ~2 Seconds)**:
  Extract `distress_model.joblib` and `emotion_model.joblib` from `D:\MANN_SAATHI_PRIVATE_BACKUP\mann_saathi_PRIVATE_with_models_and_secrets.zip` directly into `backend/ml/models/`.
- **Restart Application**:
  ```powershell
  powershell -ExecutionPolicy Bypass -File scripts\stop_app.ps1
  powershell -ExecutionPolicy Bypass -File scripts\start_app.ps1
  ```
  Re-verify `http://127.0.0.1:8000/api/health` to confirm mode is now `trained`.

### 3. Project Backup Hygiene & Storage Locations
- **Public Backup (Clean / Code & Docs Only)**:
  - **Path**: `D:\MINI PROJECT 11\mann_saathi_PUBLIC_clean.zip` (20.62 MB, 314 files)
  - **Contents**: Full application source code, unit and integration tests, evaluation sheets, documentation, demo walkthrough video, and UI assets. Safely excludes `.env`, `.venv`, `node_modules`, `*.db`, and binary model weights (`*.joblib`, `*.pt`). Safe for sharing, evaluation, or grading.
- **Private Backup (Complete with Models & Credentials)**:
  - **Path**: `D:\MANN_SAATHI_PRIVATE_BACKUP\mann_saathi_PRIVATE_with_models_and_secrets.zip` (21.71 MB, 315 files)
  - **Location**: Stored strictly **outside** the project folder at `D:\MANN_SAATHI_PRIVATE_BACKUP\`.
  - **Contents**: Complete source tree + live `backend/.env` credentials + all 4 pre-trained model weights (`distress_model.joblib`, `emotion_model.joblib`, `bilstm_distress.pt`, `textcnn_distress.pt`).
  - **Security Rule**: Contains live credentials and must never be shared, uploaded, or committed to public channels.
- **Generating Backups**:
  ```powershell
  # Public clean backup (saves inside project as clean zip)
  .\scripts\make_backup.ps1 -CustomName "mann_saathi_PUBLIC_clean.zip"

  # Private full backup (automatically writes OUTSIDE repository to D:\MANN_SAATHI_PRIVATE_BACKUP)
  .\scripts\make_backup.ps1 -IncludeModels -IncludeSecrets -CustomName "mann_saathi_PRIVATE_with_models_and_secrets.zip"
  ```

### 4. What to Do If Internet or Gemini API Fails
- **Zero-Crash Resilience**: The platform has a built-in offline localized template bank in `backend/app/data/fallback_replies.json`.
- **Automatic Trigger**: If `GEMINI_API_KEY` is blank, network connection drops, or the Google GenAI API times out (>10s), the companion immediately selects empathetic, non-repetitive responses in English, Hindi, or Kannada without crashing or showing an error.
- **Deterministic Crisis Path Remains 100% Operational**: Acute crisis detection (Layer 1 lexicon shield) and emergency helpline cards are 100% local and deterministic. They never call the LLM or external networks.

### 5. What to Say If Asked by Evaluators / Viva Examiners
> **Evaluator**: *"What happens if your internet connection fails or your Gemini API key quota runs out during a crisis?"*
>
> **Your Answer**:
> *"Mann Saathi was engineered specifically for fail-safe clinical resilience. Under no circumstances should a mental health platform crash or present a loading spinner to a student in distress. We implemented a 3-layer decoupled safety architecture:*
> 1. *First, emergency crisis detection is 100% deterministic and runs locally on sub-phrase linguistic root stems in under 1 millisecond. It never invokes the LLM or any external API.*
> 2. *Second, if internet access drops or the Gemini API is throttled, our conversation orchestrator immediately falls back to our curated, localized CBT template bank (`fallback_replies.json`) in English, Hindi, and Kannada.*
> 3. *Third, all 6 emergency helplines are bundled locally in the client application bundle, guaranteeing that students always have immediate tap-to-call access to Tele-MANAS (14416) and KIRAN (1800-599-0019) regardless of network status."*

---

## Part C: 10-Line Pre-Presentation Quick Checklist

Verify each of these 10 items right before stepping up to the podium:

1. [ ] **Backend Status**: `http://127.0.0.1:8000/api/health` returns HTTP 200 with `"status": "healthy"` and `"distress_mode": "trained-model"`.
2. [ ] **Frontend Status**: `http://127.0.0.1:5173` loads the Home dashboard with adaptive desktop sidebar navigation.
3. [ ] **Preflight Script**: `scripts/preflight_check.ps1` executed cleanly with 0 fatal errors.
4. [ ] **Helplines Verified**: SOS modal opens and displays strictly the 6 authorized national helplines (Tele-MANAS, KIRAN, iCall, Vandrevala, NIMHANS, 112).
5. [ ] **Internet / Offline Fallback**: Live network tested; if college Wi-Fi drops, confirm local template bank (`fallback_replies.json`) responds reliably.
6. [ ] **Display Ergonomics**: Display resolution set to 1920×1080 or 1280×800 with 100% scaling and browser DevTools closed.
7. [ ] **Backup Video Ready**: Offline walkthrough video (`docs/demo_backup/mann_saathi_demo_walkthrough.webm`) is open in VLC or Windows Media Player.
8. [ ] **Screenshot Catalog Ready**: Static image catalog (`docs/screenshots/INDEX.md`) is open in a background tab as a secondary contingency.
9. [ ] **Demo Credentials Tested**: Verified login with `student@demo.edu` (`DemoStudent2026!`) and verified anonymous one-click Guest mode.
10. [ ] **Presentation Assets Open**: Slide outline (`docs/SLIDE_CONTENT.md`) and minute-by-minute speaking cues (`docs/DEMO_SCRIPT.md`) are ready.

---

## Part D: "Human Must Do" Sign-Off Checklist (Clinical, Institutional & Peer Tasks)

Automated software tests verify 100% of the mathematical algorithms, cryptography, and system code. However, because this platform serves emotional well-being, the following physical, clinical, and institutional tasks **fundamentally require human judgment** and must be completed by the student team:

### 1. Clinical & Linguistic Sign-Off
- [ ] **Native-Speaker Review of Hindi & Kannada**:
  - Open `docs/TRANSLATION_REVIEW_hi.csv` (Hindi) and `docs/TRANSLATION_REVIEW_kn.csv` (Kannada) containing all 629 exported strings.
  - Review with a native speaker (preferably a student counsellor, psychology faculty, or clinician) to ensure clinical questions (PHQ-9, GAD-7) and self-care coping exercises carry zero cultural stigma.
  - Once validated, remove the `"needs_native_review": true` flags from the questionnaire JSON files.

### 2. Physical Helpline Reachability
- [ ] **Calling 14416 (Tele-MANAS) to Confirm Connection**:
  - Physically dial `14416` (and `1-800-891-4416`) from a mobile phone (Jio, Airtel, Vi) to observe live IVR audio and confirm operational status.
- [ ] **Verification of Secondary Helplines**:
  - Spot-check KIRAN (`1800-599-0019`), iCall (`9152987821` Mon–Sat daytime), Vandrevala (`9999 666 555`), NIMHANS (`080-46110007`), and Emergency (`112`).
  - Update the `"last_verified"` timestamp in `backend/app/data/helplines.json` if telephone numbers or hours change.

### 3. Peer Usability Testing
- [ ] **Testing by Classmates / Cohort Peers**:
  - Have 5 to 10 classmates use the platform without guidance across different hardware:
    - Android smartphone (< 768px portrait) to verify bottom navigation and touch targets.
    - Tablet / iPad (768px–1023px) to verify two-column card grids.
    - Laptop / Desktop ($\ge 1024$px) to verify sidebar ergonomics.
  - Check that Kannada conjuncts (e.g., ಒತ್ತಡ, ನೆಮ್ಮದಿ) and Hindi matras render crisply without "tofu" squares on older devices.
  - Collect peer feedback on conversational empathy and SOS accessibility.

### 4. Institutional Documentation & Approval
- [ ] **Customizing `docs/REPORT_TODO.md` & `docs/PROJECT_REPORT.md`**:
  - Replace placeholders (`[STUDENT_NAME]`, `[USN]`, `[PROJECT_GUIDE_NAME]`, `[COLLEGE_NAME]`, `[ACADEMIC_YEAR]`).
  - Add standard institutional pages: Title Cover, Bonafide Certificate, Student Declaration of Originality, and Acknowledgements.
- [ ] **Updating Presentation Slides**:
  - Import `docs/SLIDE_CONTENT.md` into your department's official PowerPoint / Google Slides template.
  - Ensure candidate names, USNs, and guide name are prominently featured on the title slide.
- [ ] **Project Guide & Departmental Sign-Off**:
  - Deliver a practice rehearsal to your internal Project Guide and Head of Department.
  - Walk through Chapter 8 of `docs/PROJECT_REPORT.md` (5-model ML benchmark) and explain why the lightweight TF-IDF Logistic Regression pipeline was chosen over heavy transformers.
  - Present `docs/CRISIS_REVIEW_SHEET.csv` demonstrating 100% crisis recall across 704 red-team sentences.
  - Obtain physical signatures on the Bonafide Certificate prior to final spiral or hardcover binding.

