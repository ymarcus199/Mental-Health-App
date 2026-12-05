# Mann Saathi — Native Speaker Translation & Clinical Review Guide

**Target Audience**: Native Hindi and Kannada speakers, bilingual university counsellors, clinical psychology faculty, and student evaluators.  
**Purpose**: Step-by-step protocol for reviewing, correcting, and validating 629 user-facing strings across English, Hindi, and Kannada, ensuring clinical equivalence and destigmatizing mental health language.

---

> [!CRITICAL]
> **MANDATORY POLICY ON `needs_native_review` FLAGS**:  
> Automated tools and AI agents are **STRICTLY FORBIDDEN** from clearing or removing the `"needs_native_review": true` flags from screening questionnaires (`screening_hi.json`, `screening_kn.json`) or resource files.  
> **A flag may ONLY be cleared after a certified, native-speaking human reviewer has conducted a thorough review and formally approved the translations.**

---

## 1. Overview of the Review CSV Files
All user-facing strings from frontend localization bundles, screening tools (PHQ-9 and GAD-7), psychoeducational guides, and emergency helpline cards are exported into two review sheets:
- **Hindi Review Sheet**: `docs/TRANSLATION_REVIEW_hi.csv` (629 strings)
- **Kannada Review Sheet**: `docs/TRANSLATION_REVIEW_kn.csv` (629 strings)

### Meaning of CSV Columns:
| Column Name | Purpose | What the Reviewer Should Do |
|:---|:---|:---|
| **`file`** | Relative path to the source JSON file where this string lives. | Reference only (e.g. `frontend/src/i18n/locales/hi.json`). |
| **`key`** | Programmatic dot-separated key identifier. | Reference only (e.g. `nav.chat`, `screening.phq9.question_9.text`). |
| **`english`** | The standardized English reference string. | Read this to understand the original clinical or user-interface meaning. |
| **`current_translation`** | The current automated translation in Hindi Devanagari or Kannada script. | Evaluate this string for natural tone, grammatical accuracy, and clinical appropriateness. |
| **`reviewer_correction`** | **YOUR EDITS GO HERE**: Initially blank. | If the `current_translation` is imperfect, type your improved translation here. **Leave blank if the current translation is already correct.** |
| **`reviewer_notes`** | Optional commentary on cultural nuance or dialect choices. | Note any dialect considerations, colloquial alternatives, or clinical justifications. |

---

## 2. What Reviewers Must Look For

### A. Clinical Equivalence in Screening Questionnaires (PHQ-9 & GAD-7)
Standardized psychological instruments rely on precise symptom frequency and cognitive framing:
1. **PHQ-9 Question 9 (Suicidal Ideation)**:
   - *English*: *"Thoughts that you would be better off dead, or of hurting yourself in some way"*
   - *Review Priority*: Must capture passive suicidal ideation (*"better off dead"*) and active self-harm without sounding accusatory, punitive, or legally threatening. Avoid excessively formal Sanskritized or archaic terms that a 19-year-old college student would not understand.
2. **Frequency Scale Options**:
   - `0`: Not at all (बिल्कुल नहीं / ಎಲ್ಲೂ ಇಲ್ಲ)
   - `1`: Several days (कई दिन / ಕೆಲವು ದಿನಗಳು)
   - `2`: More than half the days (आधे से अधिक दिन / ಅರ್ಧಕ್ಕಿಂತ ಹೆಚ್ಚು ದಿನಗಳು)
   - `3`: Nearly every day (लगभग हर दिन / ಪ್ರತಿದಿನವೂ)
   - *Review Priority*: Confirm that the scale increments progress logically and match standard Indian clinical guidelines.
3. **Destigmatizing Emotional Language**:
   - Avoid stigmatizing words like "पागलपन" (madness) or "ಬುದ್ಧಿಭ್ರಮಣೆ".
   - Use empathetic, validated clinical descriptors: "तनाव" / "ಒತ್ತಡ" (stress), "घबराहट" / "ಆತಂಕ" (anxiety), "उदास" / "ಖಿನ್ನತೆ" (low mood / sadness).

### B. Tone in Psychoeducational Guides (Breathing, Sleep, Exam Stress)
- Self-care guides (such as Box Breathing, 5-4-3-2-1 Grounding, Sleep Hygiene) should sound like a warm, supportive peer or senior mentor rather than an impersonal government bureaucrat.
- Ensure step-by-step instructions for physical actions (e.g. *"Inhale slowly through your nose for 4 seconds"*) use clear, action-oriented verbs.

### C. Emergency SOS Helpline Interface
- Verify that emergency instructions (e.g. *"If you or someone you know is in immediate danger, please call a helpline immediately"*) convey warmth, urgency, and non-judgmental availability.
- Confirm that operating hours (e.g., *"24 घंटे उपलब्ध", "24/7 ಲಭ್ಯ"*) are clear and accurate.

---

## 3. How to Conduct the Review (Step-by-Step for Reviewer)

1. **Open the Review Sheet**:
   Open `docs/TRANSLATION_REVIEW_hi.csv` or `docs/TRANSLATION_REVIEW_kn.csv` in Microsoft Excel, Google Sheets, or LibreOffice Calc.
   *(Make sure to open with **UTF-8 encoding** so Devanagari and Kannada scripts render properly).*
2. **Review Row by Row**:
   - Compare `english` against `current_translation`.
   - If the current translation is good, leave `reviewer_correction` empty.
   - If the translation sounds robotic, unnatural, or grammatically awkward, type the improved translation in the `reviewer_correction` cell.
3. **Save as UTF-8 CSV**:
   When finished, save the file as a standard CSV with UTF-8 encoding. Do **not** alter the header row or reorder the columns.

---

## 4. How the Development Team Applies the Corrections

Once the human reviewer returns the completed CSV file:

### Step 1: Run the Automated Application Script
From PowerShell in the project root:
```powershell
cd "D:\MINI PROJECT 11"
.\backend\.venv\Scripts\python.exe scripts/apply_translation_review.py --file docs/TRANSLATION_REVIEW_hi.csv
.\backend\.venv\Scripts\python.exe scripts/apply_translation_review.py --file docs/TRANSLATION_REVIEW_kn.csv
```
The script will:
1. Read all rows where `reviewer_correction` is non-empty.
2. Update the corresponding keys in `frontend/src/i18n/locales/`, `backend/app/data/screening_*.json`, `resources_*.json`, and `helplines.json`.
3. **Strictly preserve** all `"needs_native_review": true` flags unchanged.
4. Validate key parity across English, Hindi, and Kannada to ensure zero missing keys.

### Step 2: Verify Test Suites Pass
```powershell
# Verify frontend i18n tests pass
cd frontend
npm run test -- src/test/i18n.test.ts

# Verify backend screening tests pass
cd ..\backend
.\.venv\Scripts\pytest.exe tests/test_screening.py -v
```

### Step 3: Clearing the `needs_native_review` Flag (AFTER Human Sign-Off)
Only **after** the reviewer has signed the clinical sign-off sheet and confirmed all questions are validated:
1. Open `backend/app/data/screening_hi.json` and change `"needs_native_review": true` to `"needs_native_review": false`.
2. Open `backend/app/data/screening_kn.json` and change `"needs_native_review": true` to `"needs_native_review": false`.
3. Open `backend/app/data/resources_hi.json` and `resources_kn.json` and update their respective metadata headers.
4. Document the reviewer's name, credentials, and review date in `QA_REPORT.md`.

---

## 5. Reviewer Sign-Off Certificate

**Reviewer Name**: __________________________________________________  
**Qualifications / Role (e.g. MA Clinical Psychology, Kannada Native Speaker)**: __________________________________________________  
**Language Reviewed**: [ ] Hindi (`hi`)    [ ] Kannada (`kn`)  
**Total Rows Corrected**: _________ / 629  
**Clinical Appropriateness Confirmed**: [ ] YES    [ ] NO  
**Recommendations for Future Releases**:  
__________________________________________________________________________________________  
__________________________________________________________________________________________  

**Signature**: ______________________________________  **Date**: ___________________
