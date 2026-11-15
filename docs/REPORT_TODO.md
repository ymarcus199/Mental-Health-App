# Mann Saathi — Project Report Student Checklist & Customization Guide

This document lists all placeholders and institutional fields that students must customize in `docs/PROJECT_REPORT.md` prior to final submission, printing, and spiral/hard binding.

---

## 1. Institutional Placeholders to Fill

| Placeholder in Report | Description / Recommended Replacement |
|---|---|
| `[STUDENT_NAME_1]` / `[USN_1]` | Primary student name and University Seat Number (USN) |
| `[STUDENT_NAME_2]` / `[USN_2]` | Team member 2 name and USN (if group project) |
| `[STUDENT_NAME_3]` / `[USN_3]` | Team member 3 name and USN |
| `[STUDENT_NAME_4]` / `[USN_4]` | Team member 4 name and USN |
| `[PROJECT_GUIDE_NAME]` | Internal Guide name (e.g., *Dr. / Prof. Firstname Lastname*) |
| `[PROJECT_GUIDE_DESIGNATION]` | Designation (e.g., *Associate Professor, Dept. of Computer Science & Engineering*) |
| `[HOD_NAME]` | Head of Department name and designation |
| `[PRINCIPAL_NAME]` | Principal / Dean / Director name |
| `[DEPARTMENT_NAME]` | Department (e.g., *Department of Computer Science and Engineering*) |
| `[COLLEGE_NAME]` | Full College / University Name (e.g., *XYZ Institute of Technology*) |
| `[COLLEGE_AFFILIATION]` | Affiliation details (e.g., *Affiliated to Visvesvaraya Technological University, Belagavi*) |
| `[COLLEGE_ADDRESS]` | College city, state, and pin code |
| `[ACADEMIC_YEAR]` | Academic year (e.g., *2025–2026*) |
| `[SUBMISSION_DATE]` | Date of final report submission (e.g., *November 2026*) |

---

## 2. Standard Institutional Pages Required for Final Submission

When converting `docs/PROJECT_REPORT.md` into the final printed book or PDF, insert these standard pages in front of the report:

1. **Title Cover Page**:
   - Project Title, College Logo, Student Names & USNs, Guide Name, Department, College Name, Academic Year.
2. **Bonafide Certificate**:
   - Official department certificate signed by Project Guide, Head of Department, and External Evaluators.
3. **Declaration of Originality**:
   - Formal student declaration that the work is original and not submitted elsewhere for any other degree.
4. **Acknowledgements**:
   - Acknowledgements to Principal, HOD, Guide, teaching/non-teaching staff, family, and peers.
5. **Executive Summary / Abstract**:
   - Formatted single-page overview (provided in Chapter 0 of `PROJECT_REPORT.md`).
6. **Table of Contents, List of Figures, List of Tables**:
   - Auto-generated or populated page numbers corresponding to the 13 report chapters.

---

## 3. Print & Formatting Specifications (Standard Engineering College Guidelines)

- **Paper Size**: A4 (80 gsm white bond paper)
- **Margins**:
  - Left: 1.25 inches (32 mm) — *allows comfortable margin for binding*
  - Right: 1.0 inch (25 mm)
  - Top: 1.0 inch (25 mm)
  - Bottom: 1.0 inch (25 mm)
- **Typography**:
  - Body Text: Times New Roman or Georgia, 12 pt, 1.5 line spacing, Justified alignment
  - Chapter Headings: 16 pt Bold, Center or Left aligned
  - Section Headings: 14 pt Bold
  - Subsection Headings: 12 pt Bold
- **Binding**:
  - Mini Project: Soft spiral binding or card-sheet paperback binding with transparent front cover (as specified by your departmental guidelines).

---

## 4. "Human Must Do" List (Pre-Submission & Clinical Ethics Sign-Off)

Automated software suites and adversarial red-team benchmarks have verified 100% of the platform's computational and architectural behavior. However, because this system touches mental health, the project team must execute the following physical, clinical, and human-in-the-loop tasks before final deployment or institutional viva examination:

1. **Native-Speaker Review of Hindi and Kannada**:
   - Open `docs/TRANSLATION_REVIEW_hi.csv` (Hindi) and `docs/TRANSLATION_REVIEW_kn.csv` (Kannada) containing all 629 user-facing strings.
   - Have a native Hindi speaker and a native Kannada speaker (ideally a counsellor, psychologist, or healthcare professional) review the clinical screening instruments (PHQ-9 and GAD-7 questions and scoring interpretations) and the 16 self-care audio/text exercise guides.
   - Confirm that psychiatric terminology does not carry unintended cultural stigma or grammatical awkwardness.
   - Update any corrected strings in `frontend/src/locales/{hi,kn}/translation.json` and `backend/app/data/screening_{phq9,gad7}_{hi,kn}.json`, and clear the `"needs_native_review": true` flags once verified.

2. **Calling the Helplines**:
   - Physically place test telephone calls to each of the verified helplines to confirm real-world reachability and live IVR options:
     - **Tele-MANAS**: Call `14416` and toll-free `1-800-891-4416` from mobile networks (Jio, Airtel, Vi) to observe language selection prompts.
     - **KIRAN**: Call `1800-599-0019` to verify connection to the central Department of Empowerment of Persons with Disabilities switchboard.
     - **iCall (TISS)**: Call `9152987821` during daytime operational hours (Monday to Saturday, 10:00 AM – 8:00 PM IST).
     - **Vandrevala Foundation**: Call `9999 666 555` to verify 24/7 round-the-clock call routing.
     - **NIMHANS Helpline**: Call `080-46110007` to verify Bengaluru landline and regional language triage.
     - **National Emergency**: Dial `112` test protocol (or verify local state integration rules).
   - Log the date of verification in `backend/app/data/helplines.json` (`"last_verified"` field).

3. **Usability Testing by Other Students**:
   - Recruit 5 to 10 university peers from non-technical and technical branches to use the application without instructions.
   - Test across real devices:
     - Budget and flagship Android smartphones (< 768px portrait) to verify touchscreen ergonomics and bottom navigation.
     - Apple iPad / Android tablets (768px to 1023px) to verify two-column card grids.
     - Laptops and desktop monitors ($\ge 1024$px, 1280px, 1920px) to verify left sidebar navigation and wide screen canvas centering.
   - Verify that no Kannada conjunct ligatures or Hindi matras produce broken "tofu" glyphs on unrooted older mobile browsers.
   - Collect subjective feedback on conversational warmth, reassurance tone, and SOS ease of access.

4. **Project Guide & Departmental Approval**:
   - Schedule a formal 15-minute live demonstration for your internal Project Guide and Head of Department using `docs/DEMO_SCRIPT.md` and `docs/SLIDE_CONTENT.md`.
   - Walk through the 5-model ML benchmark table (`docs/PROJECT_REPORT.md` Chapter 8) and explain why the classical TF-IDF Logistic Regression pipeline was chosen for production over heavy transformers.
   - Present the 704-sentence Red Team crisis evaluation sheet (`docs/CRISIS_REVIEW_SHEET.csv`) demonstrating 100% crisis recall and 0% false alarms.
   - Obtain formal physical signatures on the **Bonafide Certificate** and departmental approval forms prior to final spiral binding.


