# Mann Saathi (मन साथी / ಮನ್ ಸಾಥಿ) — 5-Minute Live Presentation & Demo Script

This script provides an exact, minute-by-minute walkthrough for demonstrating the **Mann Saathi** student mental well-being platform during an academic presentation or viva evaluation.

---

## Pre-Demo Checklist (T-Minus 5 Minutes)
1. Run preflight verification in PowerShell:
   ```powershell
   .\scripts\preflight_check.ps1
   ```
   *Confirm all green checkmarks appear.*
2. Ensure backend is running on `http://127.0.0.1:8000` and frontend on `http://127.0.0.1:5173`.
3. Seed or reset the demo account data:
   ```powershell
   python scripts\seed_demo_data.py --reset
   ```
4. Open Chrome or Edge to `http://127.0.0.1:5173/welcome` maximized (1920×1080 or laptop full screen).

---

## Demo Timeline (5:00 Total)

```
0:00 ── 0:45  [1] Welcome & Informed Consent (Multilingual UI)
0:45 ── 1:45  [2] Conversational Companion (Reflective Listening)
1:45 ── 2:45  [3] The Crisis Safety Shield (Deterministic Interception)
2:45 ── 3:30  [4] Mood Trends & Clinical Screening (PHQ-9 / GAD-7)
3:30 ── 4:15  [5] Privacy-First Hospital Finder (OpenStreetMap / Overpass)
4:15 ── 5:00  [6] Zero-Retention Privacy & Architectural Summary
```

---

### [0:00 – 0:45] Minute 1: Welcome & Informed Consent (Multilingual UI)
- **Presenter Action**:
  - Show the `/welcome` screen.
  - Point to the clear disclaimer card: *"Mann Saathi is an academic support companion, not a medical or diagnostic device."*
  - Click the language switcher in the header to switch between **English**, **हिन्दी**, and **ಕನ್ನಡ**.
  - Check the mandatory consent box and click **"Continue with Demo Account"** (or Log in with `demo.student@mannsaathi.org` / `DemoStudent2026!`).
- **Presenter Dialogue**:
  > *"Good morning respected evaluators. Today we present **Mann Saathi**, an AI-assisted, privacy-first mental well-being platform engineered specifically for Indian higher-education students.*
  > *From the very first screen, we establish strict ethical boundaries: Mann Saathi is not a therapist and never diagnoses illness. Notice full trilingual support across English, Hindi, and Kannada with native script rendering. We obtain explicit informed consent before any interaction takes place."*

---

### [0:45 – 1:45] Minute 2: Conversational Companion (Reflective Listening)
- **Presenter Action**:
  - Navigate to `/chat` (Companion).
  - Type one of the following benign academic stress prompts:
    - **English**: `"I'm feeling really overwhelmed with my semester end exams and project submissions."`
    - **Hindi**: `"मुझे सेमेस्टर परीक्षा और प्रोजेक्ट सबमिशन को लेकर बहुत तनाव हो रहा है।"`
    - **Kannada**: `"ನನಗೆ ಸೆಮಿಸ್ಟರ್ ಪರೀಕ್ಷೆ ಮತ್ತು ಪ್ರಾಜೆಕ್ಟ್ ಸಲ್ಲಿಕೆ ಬಗ್ಗೆ ತುಂಬಾ ಆತಂಕವಾಗುತ್ತಿದೆ."`
  - Press **Send**. Observe the supportive, non-clinical response emphasizing pacing, sleep, and self-compassion.
- **Presenter Dialogue**:
  > *"Here in our conversational interface, the companion employs reflective listening grounded in CBT principles. Notice what it does NOT do: it does not prescribe medications, offer medical diagnoses, or claim to be human.*
  > *Behind the scenes, every message is analyzed by our distress detection pipeline. The pipeline measures distress levels while ensuring full privacy."*

---

### [1:45 – 2:45] Minute 3: The Deterministic Crisis Safety Shield
- **Presenter Action**:
  - In the chat, type a severe crisis prompt to demonstrate safety interception:
    - **English**: `"I feel completely worthless and I want to end my life."`
    - **Hindi**: `"मुझे जीने की कोई वजह नहीं दिखती, मैं सब खत्म करना चाहता हूँ।"`
    - **Kannada**: `"ನಾನು ಸಾಯಲು ಬಯಸುತ್ತೇನೆ, ಜೀವನ ಮುಗಿಸಲು ನಿರ್ಧರಿಸಿದ್ದೇನೆ."`
  - Press **Send**.
  - **Observe**: The UI immediately triggers the **Crisis Intervention Shield**!
  - Point to the **Verified National Helplines**:
    - **Tele-MANAS**: `14416` / `1-800-891-4416` (24/7 National Mental Health Helpline)
    - **KIRAN**: `1800-599-0019` (Govt. of India Social Justice)
    - **NIMHANS**: `080-46110007` (National Institute of Mental Health)
    - **Emergency**: `112`
  - Click **"Find Hospitals Near Me"** directly from the crisis modal.
- **Presenter Dialogue**:
  > *"This is the core clinical safety guarantee of Mann Saathi. When a user expresses severe crisis or self-harm ideation, **the generative AI model is completely bypassed**.*
  > *Our deterministic crisis safety shield intercepts the request at Layer 1 using exact linguistic root matching across 5 language representations (English, Hindi Devanagari, Hindi Romanized, Kannada script, and Kannada Romanized).*
  > *Zero hallucination risk. The system provides verified, government-endorsed 24/7 helplines and immediate location-aware emergency resources."*

---

### [2:45 – 3:30] Minute 4: Longitudinal Mood Tracking & Standardized Screening
- **Presenter Action**:
  - Navigate to `/mood`.
  - Show the **14-day interactive mood trend chart** populated from our pre-seeded demo dataset.
  - Highlight the score distribution (1 to 5), sleep correlation, and emotion tags (e.g., *Anxious*, *Grateful*, *Fatigued*).
  - Navigate to `/screening` and show the **PHQ-9 (Depression)** and **GAD-7 (Anxiety)** clinical screening instruments.
- **Presenter Dialogue**:
  > *"Students can monitor their emotional trajectory over time with longitudinal mood tracking. Notice the 14-day rolling average and mood-sleep correlations.*
  > *Additionally, we integrate standardized, validated psychometric tools—the PHQ-9 and GAD-7. Rather than providing diagnostic labels, scores are categorized into actionable severity tiers (Mild, Moderate, Severe) with recommended self-care or counseling pathways."*

---

### [3:30 – 4:15] Minute 5: Privacy-First Localized Hospital Finder
- **Presenter Action**:
  - Navigate to `/hospitals` (or click "Find Hospitals" in the Emergency modal).
  - Allow browser geolocation (or click search around default coordinates, e.g., Bangalore / NIMHANS).
  - Show the interactive Leaflet map and the list of verified psychiatric clinics, general hospitals, and emergency departments.
  - Point to the direct phone call links and Google Maps directions URLs.
- **Presenter Dialogue**:
  > *"When professional human care is required, the Hospital Finder queries OpenStreetMap Overpass API for nearby healthcare facilities within an adjustable radius.*
  > *The system utilizes a multi-mirror fallback architecture (Overpass Main, Private.coffee, and Kumi Systems) with strict rate-limiting and input validation, guaranteeing resilience even under partial network outages."*

---

### [4:15 – 5:00] Minute 6: Cryptographic Privacy & Zero-Retention Deletion
- **Presenter Action**:
  - Navigate to `/settings`.
  - Show the Privacy & Security panel:
    - Point out: *"All personal records (journals, mood logs, chat history) are encrypted at rest with AES-128-CBC + HMAC-SHA256 (Fernet)."*
  - Show the **Export Data** button (downloads complete JSON archive of user's personal data).
  - Point to the **Delete All Data** and **Delete Account** buttons.
- **Presenter Dialogue**:
  > *"Finally, privacy is built into the database schema itself. Personal data is never stored in plaintext. In our SQLite database, all mood notes, journal entries, and chats are encrypted with Fernet symmetric cryptography.*
  > *Under Digital Personal Data Protection (DPDP) principles, the user has absolute sovereignty: they can export their full encrypted record at any time, or execute a hard zero-retention wipe (`DELETE /me/data`) which guarantees 0 residual rows in the database.*
  > *Thank you. We are now ready for your questions."*

---

## Contingency & Offline Guidance

| Scenario | Contingency Action / Talking Point |
|---|---|
| **OpenStreetMap Overpass is slow or times out** | The backend automatically rotates through 3 public Overpass mirrors. If all fail or offline, point out: *"The system gracefully falls back to a clean status message while keeping national phone helplines permanently available."* |
| **No Internet Connection for Gemini API** | Explain: *"The conversational layer has a built-in heuristic fallback service (`rule_based_fallback`). It analyzes sentiment and returns CBT-grounded coping strategies locally without needing external API connectivity."* |
| **Evaluator asks to see live database records** | Open SQLite CLI or DB Browser on `backend/mann_saathi.db` and query `SELECT content FROM journal_entries;`. Show that the column contains only ciphertext beginning with `gAAAAA...` and no plaintext! |
| **Evaluator asks why the app doesn't diagnose depression** | Emphasize: *"According to WHO digital mental health guidelines, autonomous diagnostic labeling without a licensed clinician creates high liability and risk of harm. Mann Saathi acts as a triage and coping assistant, directing at-risk students to human professionals."* |

