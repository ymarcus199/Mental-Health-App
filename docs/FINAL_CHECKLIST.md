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

## Part B: 10-Line Pre-Presentation Quick Checklist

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

## Part C: "Human Must Do" Sign-Off Checklist (Clinical, Institutional & Peer Tasks)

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

