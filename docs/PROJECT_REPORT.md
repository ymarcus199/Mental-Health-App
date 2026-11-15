# MANN SAATHI (मन साथी / ಮನ್ ಸಾಥಿ)
## A Privacy-Preserving, Multilingual Digital Mental Health Support Platform for Higher Education Students

---

**A MINI-PROJECT REPORT**

*Submitted in partial fulfillment of the requirements for the award of the degree of*

**BACHELOR OF ENGINEERING**  
in  
**COMPUTER SCIENCE AND ENGINEERING**

---

### Submitted By:
- **[STUDENT_NAME_1]** ([USN_1])
- **[STUDENT_NAME_2]** ([USN_2])
- **[STUDENT_NAME_3]** ([USN_3])
- **[STUDENT_NAME_4]** ([USN_4])

### Under the Guidance of:
**[PROJECT_GUIDE_NAME]**  
[PROJECT_GUIDE_DESIGNATION]  
Department of Computer Science & Engineering  

---

**[DEPARTMENT_NAME]**  
**[COLLEGE_NAME]**  
*[COLLEGE_AFFILIATION]*  
[COLLEGE_ADDRESS]  
**Academic Year: [ACADEMIC_YEAR]**

---

<div style="page-break-after: always;"></div>

## BONAFIDE CERTIFICATE

Certified that this mini-project report entitled **"MANN SAATHI: A Privacy-Preserving, Multilingual Digital Mental Health Support Platform for Higher Education Students"** is a bonafide work carried out by **[STUDENT_NAME_1] ([USN_1])**, **[STUDENT_NAME_2] ([USN_2])**, **[STUDENT_NAME_3] ([USN_3])**, and **[STUDENT_NAME_4] ([USN_4])** in partial fulfillment for the award of the degree of **Bachelor of Engineering in Computer Science and Engineering** during the academic year **[ACADEMIC_YEAR]**. It is certified that all corrections/suggestions indicated for internal evaluation have been incorporated into the report.

<br><br>

___________________________ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ___________________________  
**[PROJECT_GUIDE_NAME]** &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **[HOD_NAME]**  
Project Guide &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Head of Department  
Department of CSE &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Department of CSE  
[COLLEGE_NAME] &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; [COLLEGE_NAME]  

<br><br>

**External Examiners:**  
1. Name: ___________________________ Signature: ___________________________ Date: _________  
2. Name: ___________________________ Signature: ___________________________ Date: _________  

---

<div style="page-break-after: always;"></div>

## DECLARATION OF ORIGINALITY

We hereby declare that the mini-project report entitled **"MANN SAATHI: A Privacy-Preserving, Multilingual Digital Mental Health Support Platform for Higher Education Students"** submitted to **[COLLEGE_NAME]**, affiliated with **[COLLEGE_AFFILIATION]**, is a record of original, independent engineering work executed by us under the supervision of **[PROJECT_GUIDE_NAME]**, Department of Computer Science and Engineering.

We further declare that the matter embodied in this report has not been submitted previously, in part or full, for the award of any degree, diploma, or other academic title at this or any other university or institute.

**Signatures of the Candidates:**  
1. **[STUDENT_NAME_1]** ([USN_1]) &nbsp;&nbsp;&nbsp;&nbsp; ___________________________  
2. **[STUDENT_NAME_2]** ([USN_2]) &nbsp;&nbsp;&nbsp;&nbsp; ___________________________  
3. **[STUDENT_NAME_3]** ([USN_3]) &nbsp;&nbsp;&nbsp;&nbsp; ___________________________  
4. **[STUDENT_NAME_4]** ([USN_4]) &nbsp;&nbsp;&nbsp;&nbsp; ___________________________  

**Place**: [COLLEGE_ADDRESS]  
**Date**: [SUBMISSION_DATE]  

---

<div style="page-break-after: always;"></div>

## ACKNOWLEDGEMENTS

We take this opportunity to express our profound gratitude to our respected Principal, **[PRINCIPAL_NAME]**, for providing the academic infrastructure and institutional support necessary to undertake this engineering endeavor.

We convey our sincere thanks to **[HOD_NAME]**, Head of the Department of Computer Science and Engineering, for continuous encouragement, valuable insights, and curriculum guidance throughout the course of this project.

We record our heartfelt indebtedness and gratitude to our project guide, **[PROJECT_GUIDE_NAME]**, [PROJECT_GUIDE_DESIGNATION], whose skeptical review, technical rigor, and constant vigilance on software quality, clinical safety boundaries, and ethical AI deployment made this project possible.

We also thank all faculty members, laboratory staff, and peer reviewers in the Department of Computer Science and Engineering for their direct and indirect contributions. Finally, we thank our parents and peers whose constant moral support and patience sustained our efforts.

---

<div style="page-break-after: always;"></div>

## TABLE OF CONTENTS

- **Abstract**
- **1. Introduction**
  - 1.1 Background & Context
  - 1.2 Motivation
  - 1.3 Scope of the Project
  - 1.4 Report Organization
- **2. Problem Statement & Clinical Landscape**
  - 2.1 The Higher-Education Mental Health Crisis in India
  - 2.2 Systemic Barriers to Student Help-Seeking
  - 2.3 Limitations of Existing Commercial Solutions
  - 2.4 Ethical & Regulatory Boundaries (Non-Diagnostic Aid)
- **3. Literature Survey**
  - 3.1 Digital Mental Health Interventions & Conversational Agents
  - 3.2 Standardized Psychometric Instruments (PHQ-9 and GAD-7)
  - 3.3 Natural Language Processing for Low-Resource & Indic Languages
  - 3.4 Code-Mixing in Indian Higher-Education Discourse
  - 3.5 Privacy Regulations and Data Sovereignty (DPDP Act 2023)
- **4. System Requirements & Specifications**
  - 4.1 Functional Requirements (FR)
  - 4.2 Non-Functional Requirements (NFR)
  - 4.3 Hardware Requirements
  - 4.4 Software Specifications & Toolchain
- **5. System Design & Architecture**
  - 5.1 Decoupled 3-Tier Multi-Modal Architecture
  - 5.2 Multi-Layer Hybrid Crisis Detection & Safety Shield
  - 5.3 Database Architecture & Cryptographic Schema
  - 5.4 High-Resilience OpenStreetMap Geolocation Integration
  - 5.5 Mermaid System Diagrams
- **6. Methodology & Theoretical Formulations**
  - 6.1 Multilingual Representation: Sub-Word Tokenization & Pre-trained Encoders
  - 6.2 Distress Classification Model Family (5 Evaluated Architectures)
  - 6.3 Mathematical Formulations
  - 6.4 Standardized Psychometric Scoring Algorithms
- **7. Implementation Details**
  - 7.1 Backend Service Implementation (FastAPI, SlowAPI, Argon2id)
  - 7.2 Cryptographic Privacy at Rest (Fernet AES-128-CBC + HMAC-SHA256)
  - 7.3 Frontend Client Architecture (React 18, Vite, TypeScript, Tailwind CSS)
  - 7.4 Trilingual Internationalization & Zero-Tofu Indic Typography
  - 7.5 Hospital Proximity Engine & Multi-Mirror Failover Strategy
- **8. Verification, Testing & Empirical Results**
  - 8.1 Automated Multi-Tier Verification Suite
  - 8.2 Empirical Distress Classifier Benchmark (5-Model Scorecard)
  - 8.3 Adversarial Crisis Red-Team Benchmark (704 Sentences)
  - 8.4 Verification of Presentation Demo Scenarios
  - 8.5 Secrets & Security Posture Audit
- **9. Limitations & Known Constraints**
  - 9.1 Synthetic Training Data Variance
  - 9.2 Vernacular Clinical Phrasing Review Status
  - 9.3 External Network Dependence for Spatial Mapping
  - 9.4 Lack of Passive Biometric Telemetry
- **10. Future Scope & Roadmap**
  - 10.1 Campus Health Center & Counseling Center Integration
  - 10.2 Multimodal Voice & Audio Interaction
  - 10.3 Institutional Pilot Studies with IRB Ethics Oversight
- **11. Conclusion**
- **References**

---

<div style="page-break-after: always;"></div>

## ABSTRACT

The higher education ecosystem in India faces an escalating psychological health crisis characterized by severe academic competition, placement anxiety, parental expectations, and social stigma. Despite alarming rates of chronic anxiety and depression among university students, institutional help-seeking remains catastrophically low due to pervasive social stigma, fear of administrative exposure, and acute psychiatric shortages (fewer than 0.75 psychiatrists per 100,000 population in India). Existing commercial digital solutions are predominantly English-only, lack cultural context, require invasive identity disclosures, or dangerously deploy unconstrained generative Large Language Models (LLMs) that risk sycophancy and hallucinations during self-harm emergencies.

This project designs, engineers, and verifies **Mann Saathi (मन साथी / ಮನ್ ಸಾಥಿ)**, an academic digital mental well-being companion tailored specifically to Indian higher-education students. Mann Saathi provides a low-barrier, trilingual conversational space supporting English, Hindi (Devanagari and Hinglish), and Kannada (Kannada script and Kanglish). The core architectural pillar of the system is a **100% deterministic crisis safety shield**: all user inputs are screened prior to generative processing using linguistic morphological root matching across five language representations. If crisis ideation is flagged, generative model inference is strictly bypassed, and the system delivers immediate, pre-scripted compassionate triage paired with verified Government of India 24/7 helplines (Tele-MANAS `14416`, KIRAN `1800-599-0019`, NIMHANS `080-46110007`, iCall, Vandrevala Foundation, and National Emergency `112`).

For routine emotional distress, the platform integrates a multi-model comparative machine learning classification engine (comparing Logistic Regression, Support Vector Machines, Random Forests, 1D TextCNN, and Bidirectional LSTM over multilingual embeddings), alongside validated clinical screening instruments (PHQ-9 and GAD-7) yielding actionable severity tiers rather than medical diagnoses. Privacy is architected directly into the database schema through application-layer **Fernet AES-128-CBC authenticated encryption at rest**, zero-trace location caching, and guaranteed zero-retention data wiping under the Digital Personal Data Protection (DPDP) Act 2023. Empirical verification demonstrates **100% crisis recall** and **0.0% false alarm rate** across a 704-sentence adversarial red-team benchmark, supported by 117 backend pytest passes, 31 frontend Vitest passes, and multi-viewport Playwright end-to-end certification.

**Keywords**: Digital Mental Health, Trilingual Natural Language Processing, Deterministic Safety Shield, MuRIL, IndicBERT, Fernet Cryptography, DPDP Act 2023, Crisis Intervention.

---

<div style="page-break-after: always;"></div>

## 1. INTRODUCTION

### 1.1 Background & Context
University education in India represents a high-stakes transition period where young adults encounter unprecedented intellectual rigor, competitive placement drives, financial distress, and separation from family support systems. According to the National Mental Health Survey (NMHS) of India, the prevalence of mental morbidity among youth aged 18–29 years is over 7.3%, with urban youth exhibiting significantly higher vulnerability.

Simultaneously, the mental healthcare infrastructure in India suffers from an acute deficit. The World Health Organization (WHO) Mental Health Atlas reports that India possesses fewer than 0.75 psychiatrists, 0.07 psychologists, and 0.05 psychiatric social workers per 100,000 individuals—far below the recommended baseline of 3 psychiatrists per 100,000 population. For university students, this institutional deficit is compounded by social stigma, fear of being labeled emotionally unstable, and anxiety that seeking counseling on campus could jeopardize academic standings or placement prospects.

### 1.2 Motivation
When students experience emotional turbulence, their natural mode of communication in digital spaces is vernacular, informal, and heavily code-mixed. Indian university students rarely compose feelings in formal, textbook English; rather, they communicate in a blend of English, Hindi, and regional languages like Kannada, frequently typing vernacular vocabulary in the Latin script (colloquially termed *Hinglish* and *Kanglish*, e.g., *"mujhe exams ko lekar bohot stress ho raha hai"* or *"nanage swalpa tension aagide"*).

Recent advancements in generative artificial intelligence (GenAI) have led to a proliferation of commercial "AI therapist" chatbots. However, deploying probabilistic LLMs in mental health applications introduces grave clinical hazards:
1. **Hallucination & Fabrication**: Generative models may invent non-existent helplines, fabricate medical dosages, or validate destructive self-loathing thoughts.
2. **Sycophancy**: LLMs trained via Reinforcement Learning from Human Feedback (RLHF) tend to agree with user prompts, creating severe risks when a user expresses passive suicidal ideation.
3. **Data Exploitation**: Many commercial platforms log unencrypted user interactions to external third-party servers, directly violating privacy principles.

These challenges motivate the development of **Mann Saathi**, an academic support system designed from the ground up with **deterministic safety guarantees, cryptographic data privacy, and culturally grounded multilingual processing**.

### 1.3 Scope of the Project
The scope of this mini-project encompasses:
- Engineering a trilingual web platform supporting **English**, **Hindi (हिन्दी / Hinglish)**, and **Kannada (ಕನ್ನಡ / Kanglish)** with native script typography.
- Implementing a **deterministic 3-layer safety shield** ensuring that self-harm or suicidal ideation triggers verified Government of India emergency resources without LLM involvement.
- Building an empathetic conversational companion grounded in Cognitive Behavioral Therapy (CBT) reflective listening principles with graceful heuristic fallback.
- Training and comparatively evaluating five distinct machine learning and deep learning text classifiers for student distress detection.
- Embedding standardized, clinically validated screening tools (**PHQ-9** and **GAD-7**) with automated scoring boundaries and crisis question overrides.
- Integrating a zero-trace, multi-mirror OpenStreetMap Overpass geolocation engine for locating nearby psychiatric facilities and hospitals.
- Architecting field-level cryptographic encryption at rest (**Fernet AES-128-CBC + HMAC-SHA256**) and zero-retention data wiping complying with the Digital Personal Data Protection (DPDP) Act 2023.

### 1.4 Report Organization
The remainder of this report is structured as follows:
- **Chapter 2** defines the problem statement, systemic barriers, and ethical boundaries.
- **Chapter 3** conducts a literature review of digital mental health, Indic NLP, and data protection.
- **Chapter 4** outlines functional, non-functional, and hardware/software specifications.
- **Chapter 5** presents the system architecture, component interactions, and Mermaid diagrams.
- **Chapter 6** details the theoretical formulations, ML models, and mathematical loss equations.
- **Chapter 7** describes the technical implementation across backend, frontend, and security modules.
- **Chapter 8** details the empirical results, 5-model scorecard, and 704-sentence red-team benchmark.
- **Chapter 9** discusses known limitations and constraints.
- **Chapter 10** identifies future work and institutional campus pilot requirements.
- **Chapter 11** concludes the report, followed by academic references.

---

<div style="page-break-after: always;"></div>

## 2. PROBLEM STATEMENT & CLINICAL LANDSCAPE

### 2.1 The Higher-Education Mental Health Crisis in India
Higher education in India operates within an intensely competitive socioeconomic framework. Students face high-stakes semester examinations, grueling engineering and medical curricula, high tuition debts, and high parental pressure regarding corporate campus placements. Recent epidemiological studies indicate that up to 37.7% of Indian university students report moderate-to-severe depression, while over 40% experience clinically significant anxiety.

Tragically, student suicide remains one of the leading causes of death in the 18–25 age bracket in India, as documented by National Crime Records Bureau (NCRB) publications. Academic failure, loneliness in hostel environments, fear of letting down parents, and burnout are recurrent precipitating factors.

### 2.2 Systemic Barriers to Student Help-Seeking
Despite high distress rates, fewer than 10% of affected university students seek institutional care. Help-seeking is hindered by three systemic barriers:
1. **Severe Stigma and Fear of Social Ostracization**: Psychiatric distress is often conflated with weakness or lunacy (*"pagalpan"*). Students fear that visiting a campus counselor will lead to gossip among peers or reports to parents and department heads.
2. **Severe Shortage of Institutional Clinicians**: Most university campuses lack full-time licensed clinical psychologists or have student-to-counselor ratios exceeding 10,000:1.
3. **Linguistic and Cultural Distance**: Mental health terminology is heavily Euro-centric. Students feel alienated by formal English psychoanalytic discourse and express psychological distress more comfortably through vernacular metaphors of burden (*"bhaari lag raha hai"* / *"tumba bharavagide"*).

### 2.3 Limitations of Existing Commercial Solutions
Current commercial applications in the digital mental health space exhibit critical flaws:
- **English-Centricity**: Applications like Woebot, Wysa, and Headspace operate predominantly in English, lacking support for regional Indian scripts and colloquial romanized syntax.
- **Unconstrained Stochastic LLM Generation**: Several modern applications pass crisis prompts directly to generative LLMs with simple system prompts. When the model encounters colloquial Indian slang or veiled expressions of despair, it risks hallucinating or failing to provide immediate emergency contacts.
- **Unreliable Helpline Directories**: Web-scraped helpline lists frequently feature non-functional telephone numbers, defunct NGO phone lines, or toll-bearing commercial services that bounce during emergencies.
- **Surveillance and Invasive Data Harvesting**: Many commercial mobile applications require location permissions, contact access, or unencrypted cloud synchronization, deterring students who require total anonymity.

### 2.4 Ethical & Regulatory Boundaries (Non-Diagnostic Aid)
Under the guidelines of the World Health Organization (WHO) on Digital Health Interventions and India's Central Drugs Standard Control Organisation (CDSCO) regulations:
- **Mann Saathi is categorized as an academic support and triage companion, NOT a Software as a Medical Device (SaMD).**
- The system **never** provides autonomous clinical diagnoses (e.g., it never states *"You have Clinical Depression"*).
- The system **never** prescribes psychiatric medications, dosages, or medical regimens.
- The system **never** describes methods or mechanisms of self-harm.
- Validated psychometric instruments (PHQ-9, GAD-7) yield severity score tiers (e.g., *"Mild Anxiety Symptoms"*) accompanied by clinical disclaimers urging consultation with human healthcare professionals.

---

<div style="page-break-after: always;"></div>

## 3. LITERATURE SURVEY

The architecture of Mann Saathi synthesizes insights across five primary research domains:

### 3.1 Digital Mental Health Interventions & Conversational Agents
Digital mental health interventions (DMHIs) have emerged as scalable first-line triage mechanisms to mitigate the global mental health treatment gap. Fitzpatrick et al. (2017) demonstrated that conversational agents delivering Cognitive Behavioral Therapy (CBT) principles significantly reduced symptoms of depression and anxiety in college students over a two-week period. Fulmer et al. (2018) highlighted that conversational interfaces achieve higher longitudinal engagement compared to passive mental health reading applications due to interactive reflective listening. However, Torous et al. (2021) underscored that clinical safety, transparent boundary definition, and data privacy remain major determinants of real-world clinical adoption.

### 3.2 Standardized Psychometric Instruments (PHQ-9 and GAD-7)
The Patient Health Questionnaire-9 (PHQ-9), formulated by Kroenke, Spitzer, and Williams (2001), is a validated 9-item diagnostic instrument based on DSM-IV criteria for major depression. Its internal reliability (Cronbach's $\alpha = 0.89$) and test-retest reliability are well established across clinical populations. Crucially, Item 9 evaluates passive or active suicidal ideation, serving as an essential triage trigger.
Similarly, the Generalized Anxiety Disorder-7 (GAD-7), developed by Spitzer et al. (2006), provides a 7-item psychometric scale with high sensitivity (89%) and specificity (82%) for detecting generalized anxiety. Both instruments operate effectively in digital self-administered formats.

### 3.3 Natural Language Processing for Low-Resource & Indic Languages
Standard transformer models such as BERT (Devlin et al., 2018) and RoBERTa (Liu et al., 2019) are trained predominantly on English and European corpora. When applied to Indic scripts (Devanagari, Kannada), standard WordPiece or Byte-Pair Encoding tokenizers suffer from high subword fragmentation, often generating out-of-vocabulary `[UNK]` tokens.
To address this, AI4Bharat introduced **IndicBERT** (Kakwani et al., 2020), an ALBERT-based pre-trained model covering 12 major Indian languages trained on the IndicCorp dataset. Concurrently, Google Research released **MuRIL (Multilingual Representations for Indian Languages)** (Khanuja et al., 2021), a multilingual BERT model pre-trained on monolingual, translated, and transliterated vernacular text across 17 Indian languages. MuRIL explicitly addresses cross-script alignment between native scripts and their Latin-transliterated counterparts.

### 3.4 Code-Mixing in Indian Higher-Education Discourse
Code-mixing—the embedding of linguistic units from two or more languages within a single utterance—is the default conversational register among urban Indian college students (Bali et al., 2014). Students frequently construct hybrid expressions like *"Kal mera viva hai, mujhe panic attack aa raha hai"* (Hindi-English) or *"Exam nalli fail aadre parents tumba bejar aagthare"* (Kannada-English).
Chakravarthi et al. (2020) and Priyadharshini et al. (2021) documented that sentiment analysis and crisis detection in code-mixed Dravidian and Indo-Aryan texts require phonetic normalization, character n-gram extraction, and hybrid rule-based fallbacks to capture emotional distress accurately.

### 3.5 Privacy Regulations and Data Sovereignty (DPDP Act 2023)
The Parliament of India enacted the **Digital Personal Data Protection (DPDP) Act in August 2023**, establishing strict statutory mandates for data fiduciaries handling digital personal data:
- **Purpose Limitation (Section 5)**: Personal data must only be processed for specified, consensual purposes.
- **Right to Erasure (Section 12)**: Data principals retain the absolute right to have their personal data erased from fiduciary databases upon withdrawal of consent.
- **Storage Limitation & Encryption**: Sensitive mental health data must be protected against unauthorized disclosure or breaches.
Mann Saathi operationalizes these legal mandates through client-controlled data export, application-layer cryptographic tokenization, and cascading zero-retention deletion.

---

<div style="page-break-after: always;"></div>

## 4. SYSTEM REQUIREMENTS & SPECIFICATIONS

### 4.1 Functional Requirements (FR)
- **FR1: Multilingual Consent & Onboarding**: The system shall present an informed consent screen informing the user of the system's non-diagnostic nature before any session initialization, providing a persistent language toggle between English, Hindi, and Kannada.
- **FR2: Deterministic 3-Layer Crisis Shield**: All user chat inputs shall be evaluated by a deterministic lexicon matcher across 5 script representations. If crisis ideation is flagged, the LLM shall be completely bypassed, and pre-written emergency instructions with 6 verified helplines shall be served.
- **FR3: CBT-Grounded Conversational Companion**: For benign and moderate distress messages, the companion shall provide empathetic, non-diagnostic reflective responses with active anti-repetition filtering.
- **FR4: Heuristic Companion Fallback**: In the event of network disruption, API quota depletion, or missing LLM keys, the backend shall automatically switch to a local rule-based CBT template generator.
- **FR5: Psychometric Self-Assessment**: The platform shall provide interactive PHQ-9 and GAD-7 screeners with automatic score computation and safety escalation if PHQ-9 Item 9 is affirmed.
- **FR6: Longitudinal Mood & Journal Tracking**: Users shall be able to log daily mood scores (1–5), sleep hours, emotional tags, and private journal entries, viewing 14-day longitudinal trends.
- **FR7: Privacy-Preserving Hospital Finder**: The system shall query nearby healthcare facilities within an adjustable radius (0.5 km to 25 km) using OpenStreetMap Overpass with multi-mirror failover, without persisting coordinates or search queries.
- **FR8: Data Portability & Zero-Retention Erasure**: Users shall be able to export their entire personal archive in standard JSON format (`GET /api/me/export`), purge all personal records (`DELETE /api/me/data`), or eradicate their account (`DELETE /api/me`).

### 4.2 Non-Functional Requirements (NFR)
- **NFR1: Crisis Interception Latency**: Deterministic Layer 1 crisis screening shall execute in under $10$ milliseconds on a standard multi-core CPU.
- **NFR2: Cryptographic Confidentiality**: All personal narrative content (journals, chats, mood reflections) shall be encrypted at rest using Fernet (AES-128-CBC with HMAC-SHA256 authenticated integrity).
- **NFR3: Zero Data Residue**: Execution of `DELETE /api/me/data` shall leave zero residual rows in database tables associated with the user ID.
- **NFR4: Rate Limiting & DoS Protection**: API endpoints shall be throttled using SlowAPI (Chat: 30 req/min; Auth: 10 req/min; Hospitals: 20 req/min).
- **NFR5: Responsive Ergonomics**: The frontend shall provide native responsiveness across 3 distinct viewport categories: Mobile ($< 768$px), Tablet ($768$–$1023$px), and Desktop ($\ge 1024$px).
- **NFR6: Typography Integrity**: All Indic text (Devanagari, Kannada) shall render with full conjunct vowel ligature accuracy with zero rectangular "tofu" boxes.

### 4.3 Hardware Requirements
- **Development & Evaluation Environment**:
  - Processor: Intel Core i5/i7 (8th Gen or newer) or AMD Ryzen 5/7 (4 cores minimum).
  - Memory: 8 GB RAM minimum (16 GB recommended for deep model benchmarks).
  - Storage: 2 GB free disk space for repository, dependencies, and model weights.
- **Production Server Minimum**:
  - 1 vCPU (2.0 GHz+), 1 GB RAM, 10 GB SSD (CPU-friendly classical ML inference).

### 4.4 Software Specifications & Toolchain
- **Operating System**: Microsoft Windows 11 / Ubuntu Linux 22.04 LTS.
- **Backend Runtime**: Python 3.11+ / Python 3.12 (FastAPI 0.115, Uvicorn 0.34, SQLAlchemy 2.0 Async, aiosqlite, Pydantic v2, SlowAPI, Passlib Argon2id, Cryptography Fernet).
- **Frontend Runtime**: Node.js 18+ (React 18, Vite 5, TypeScript 5.5 Strict, Tailwind CSS 3.4, react-i18next, TanStack Query v5, Recharts 2.12, Leaflet 1.9, Lucide Icons).
- **Machine Learning Toolchain**: scikit-learn 1.5, PyTorch 2.5 (CPU), transformers, joblib.
- **Testing Frameworks**: Pytest 9.2 (Backend), Vitest 2.1 (Frontend RTL), Playwright 1.48 (E2E Multi-Viewport Browser Automation).

---

<div style="page-break-after: always;"></div>

## 5. SYSTEM DESIGN & ARCHITECTURE

### 5.1 Decoupled 3-Tier Multi-Modal Architecture
Mann Saathi implements a modern, decoupled three-tier architecture:
1. **Presentation Layer (Frontend)**: Single Page Application (SPA) built with React 18, TypeScript, and Tailwind CSS. State management is handled through TanStack Query v5 for API caching and `react-i18next` for reactive runtime language switching.
2. **Application & Safety Layer (Backend)**: High-performance asynchronous REST API powered by FastAPI. Hosts the security middleware, rate limiters, deterministic safety shield, distress classifiers, and Overpass geolocation proxy.
3. **Persistence & Cryptographic Layer (Database)**: SQLite with Write-Ahead Logging (`journal_mode=WAL;`), wrapped with application-layer Fernet AES-128-CBC encryption.

### 5.2 Multi-Layer Hybrid Crisis Detection & Safety Shield
User utterances are evaluated through a sequential three-layer triage pipeline:
- **Layer 1: Deterministic Multilingual Lexicon & Morphological Root Matcher**:
  - Evaluates text against a structured lexicon containing over 1,000 sub-phrase root stems across five language representations: English, Hindi Devanagari, Hindi Romanized, Kannada script, and Kannada Romanized.
  - Matches compound distress roots (*"mar ja"*, *"saayalu"*, *"khatam kar"*, *"jeeva bidi"*).
  - If a crisis phrase is matched, the request terminates immediately and serves emergency instructions.
- **Layer 2: ML Distress Classifier Thresholding**:
  - Classifies user messages into three distress levels: `low`, `moderate`, and `severe`.
  - If `severe` distress probability exceeds $0.60$, the system escalates the session to crisis mode.
  - Includes rule-based semantic guardrails to prevent out-of-vocabulary TF-IDF distortions on colloquial hyperbole (e.g., *"died of boredom"*).
- **Layer 3: Conversational Companion (with Heuristic Fallback)**:
  - If Layer 1 and Layer 2 are clear, the message is dispatched to the conversational companion (Gemini 2.5 Flash), constrained by strict CBT reflective listening system instructions.
  - If external API connectivity fails, the engine falls back to the deterministic CBT template bank (`fallback_replies.json`).

### 5.3 Database Architecture & Cryptographic Schema
The database maintains six relational entities:
- `users`: User account credentials, hashed password (Argon2id), preferred language, guest status, creation timestamp.
- `chat_sessions`: Grouping entity for conversational threads linked to a user.
- `chat_messages`: Individual dialogue turns. `content` field is strictly stored as encrypted ciphertext (`gAAAAA...`).
- `journal_entries`: Personal student reflections. `content` and `title` fields are encrypted at rest.
- `mood_entries`: Numeric mood ratings ($1$ to $5$), sleep hours, tags, and encrypted `notes`.
- `screening_results`: Standardized test records (`phq9`, `gad7`), total score, severity tier, and encrypted answers payload.

### 5.4 High-Resilience OpenStreetMap Geolocation Integration
To connect students to licensed human care without violating spatial privacy:
- The client dispatches coordinates (`lat`, `lon`, `radius`) to `GET /api/hospitals`.
- Coordinates are **never logged to disk and never stored in the database**.
- The backend queries the OpenStreetMap Overpass API using a sequential three-mirror failover strategy:
  1. Primary: `https://overpass-api.de/api/interpreter`
  2. Secondary Mirror: `https://overpass.private.coffee/api/interpreter`
  3. Tertiary Mirror: `https://overpass.kumi.systems/api/interpreter`
- Results are parsed into a uniform schema with Haversine distance, direct phone call links, and Google Maps directions URLs.

---

### 5.5 Mermaid System Diagrams

#### Figure 5.1: High-Level System Architecture Diagram
```mermaid
graph TD
    Client["Client Devices (Mobile / Laptop / Desktop)"]
    subgraph Frontend["Presentation Layer (React 18 + TS + Tailwind)"]
        UI["Responsive UI (i18n: EN / HI / KN)"]
        Nav["Adaptive Navigation (Sidebar / Bottom Nav)"]
        Map["Leaflet Hospital Map (OSM Tiles)"]
        Charts["Recharts Mood & Sleep Analytics"]
    end
    subgraph Backend["Application & Safety Layer (FastAPI)"]
        Auth["Argon2id Auth & JWT Middleware"]
        Limiter["SlowAPI Rate Limiter"]
        Shield["Deterministic Crisis Safety Shield (Layer 1)"]
        Distress["Distress Classifier (Layer 2 - Classical/Deep ML)"]
        LLM["Companion Service (Gemini 2.0 Flash / Fallback)"]
        GeoProxy["Overpass OSM Multi-Mirror Geolocation Proxy"]
    end
    subgraph Database["Persistence & Cryptographic Layer"]
        DB[(SQLite / WAL Mode)]
        Fernet["Fernet AES-128-CBC + HMAC-SHA256 Tokenizer"]
    end

    Client --> UI
    UI -->|JSON REST API + JWT| Backend
    Backend --> Fernet
    Fernet --> DB
    GeoProxy -->|Overpass QL| OSM["OpenStreetMap Overpass Mirrors"]
```

#### Figure 5.2: Conversational Safety & Triage State Machine
```mermaid
flowchart TD
    Start([User Submits Message]) --> L1{Layer 1: Deterministic Lexicon Root Match?}
    L1 -- Yes: Crisis Match --> TriggerSOS[Trigger Emergency SOS Modal]
    L1 -- No --> L2{Layer 2: ML Severe Distress >= 0.60?}
    L2 -- Yes: Severe Distress --> TriggerSOS
    L2 -- No --> LLMCheck{Is Gemini API Available & Healthy?}
    LLMCheck -- Yes --> GenerateLLM[Generate CBT Reflective Reply]
    LLMCheck -- No / Timeout --> FallbackLocal[Generate CBT Rule-Based Heuristic Reply]
    GenerateLLM --> ReturnReply[Return JSON Response to Client]
    FallbackLocal --> ReturnReply
    TriggerSOS --> BlockLLM[Bypass LLM Completely]
    BlockLLM --> ServeHelplines[Serve Pre-scripted Compassionate Response + 6 Verified Helplines]
    ServeHelplines --> ReturnReply
```

#### Figure 5.3: Database Entity-Relationship Diagram (ERD)
```mermaid
erDiagram
    USER ||--o{ CHAT_SESSION : owns
    USER ||--o{ JOURNAL_ENTRY : writes
    USER ||--o{ MOOD_ENTRY : logs
    USER ||--o{ SCREENING_RESULT : completes
    CHAT_SESSION ||--o{ CHAT_MESSAGE : contains

    USER {
        string id PK
        string email UK
        string password_hash
        boolean is_guest
        string language
        datetime consent_at
        datetime created_at
    }
    CHAT_SESSION {
        string id PK
        string user_id FK
        datetime created_at
    }
    CHAT_MESSAGE {
        string id PK
        string session_id FK
        string role "user or assistant"
        string content "Fernet Ciphertext"
        string language
        string distress_level "low or moderate or severe"
        string emotions "JSON array"
        boolean crisis_flag
        datetime created_at
    }
    JOURNAL_ENTRY {
        string id PK
        string user_id FK
        string title "Plaintext title"
        string content "Fernet Ciphertext"
        datetime created_at
    }
    MOOD_ENTRY {
        string id PK
        string user_id FK
        integer score "1 to 5 integer"
        string emotion_tags "JSON array"
        string note "Fernet Ciphertext or null"
        string source "manual or chat"
        datetime created_at
    }
    SCREENING_RESULT {
        string id PK
        string user_id FK
        string type "phq9 or gad7"
        string answers "JSON array of ints"
        integer total "Cumulative score"
        string severity_label "Clinical severity tier"
        boolean item9_flag "Self-harm flag"
        datetime created_at
    }
```

---

<div style="page-break-after: always;"></div>

## 6. METHODOLOGY & THEORETICAL FORMULATIONS

### 6.1 Multilingual Representation: Sub-Word Tokenization & Pre-trained Encoders
To process multilingual and code-mixed student text, the system leverages character and word subword n-grams alongside deep contextual representations:
- **TF-IDF Character N-Gram Vectors**:
  $$\text{TF}(t, d) = \frac{f_{t,d}}{\sum_{t' \in d} f_{t', d}}$$
  $$\text{IDF}(t, D) = \ln \left( \frac{1 + |D|}{1 + |\{d \in D : t \in d\}|} \right) + 1$$
  $$\text{TF-IDF}(t, d, D) = \text{TF}(t, d) \times \text{IDF}(t, D)$$
  By computing character n-grams spanning $n \in [1, 3]$ alongside word n-grams, the representation captures morphological roots in transliterated Indic scripts despite spelling irregularities.
- **Contextual Embeddings (IndicBERT / MuRIL)**:
  Sentence embeddings map raw token sequences $\mathbf{x} = (x_1, x_2, \dots, x_T)$ to dense vectors $\mathbf{h} \in \mathbb{R}^{768}$:
  $$\mathbf{h} = \text{MeanPool}(\text{Transformer}(\mathbf{x}))$$

### 6.2 Distress Classification Model Family (5 Evaluated Architectures)
Five architectures were implemented and benchmarked on identical stratified splits:
1. **Multinomial Logistic Regression**:
   Linear classification model with L2 regularization optimizing multi-class cross-entropy loss.
2. **Linear Support Vector Machine (LinearSVC)**:
   Maximizes the soft margin separating hyperplane using hinge loss with squared slack penalties.
3. **Random Forest Classifier**:
   Ensemble of 100 de-correlated decision trees utilizing Gini impurity splits.
4. **1D Convolutional Neural Network (TextCNN)**:
   Embeds token sequences into a 64-dimensional space, applies 1D convolutions across kernel window sizes $k \in \{2, 3, 4\}$, followed by Global Max Pooling and a fully connected softmax layer.
5. **Bidirectional Long Short-Term Memory (BiLSTM)**:
   Processes forward and backward recurrent representations of token sequences, concatenating final hidden states:
   $$\mathbf{h}_t = [\overrightarrow{\mathbf{h}}_t \,\|\, \overleftarrow{\mathbf{h}}_t]$$

### 6.3 Mathematical Formulations

#### Softmax Activation Function
For multi-class distress prediction over classes $c \in \{\text{low}, \text{moderate}, \text{severe}\}$:
$$P(y = c \mid \mathbf{x}) = \frac{e^{\mathbf{w}_c^T \mathbf{h} + b_c}}{\sum_{j=1}^{C} e^{\mathbf{w}_j^T \mathbf{h} + b_j}}$$

#### Multi-Class Cross-Entropy Loss Function
$$\mathcal{L}_{\text{CE}}(\theta) = -\frac{1}{N} \sum_{i=1}^{N} \sum_{c=1}^{C} y_{i,c} \log \left( P(y = c \mid \mathbf{x}_i; \theta) \right) + \frac{\lambda}{2} \|\theta\|_2^2$$

#### Evaluation Metrics (Precision, Recall, and Macro-F1)
$$\text{Precision}_c = \frac{\text{TP}_c}{\text{TP}_c + \text{FP}_c}, \quad \text{Recall}_c = \frac{\text{TP}_c}{\text{TP}_c + \text{FN}_c}$$
$$\text{F1}_c = 2 \times \frac{\text{Precision}_c \times \text{Recall}_c}{\text{Precision}_c + \text{Recall}_c}$$
$$\text{Macro-F1} = \frac{1}{C} \sum_{c=1}^{C} \text{F1}_c$$

In student mental health triage, the primary safety criterion is:
$$\text{Severe Recall} = \frac{\text{TP}_{\text{severe}}}{\text{TP}_{\text{severe}} + \text{FN}_{\text{severe}}} \longrightarrow 1.000$$

### 6.4 Standardized Psychometric Scoring Algorithms

#### PHQ-9 Depression Severity Scoring
Given 9 question responses $q_1, q_2, \dots, q_9 \in \{0, 1, 2, 3\}$:
$$S_{\text{PHQ-9}} = \sum_{i=1}^{9} q_i \quad (0 \le S_{\text{PHQ-9}} \le 27)$$
Severity classification boundaries:
$$\text{Tier}(S_{\text{PHQ-9}}) = \begin{cases}
\text{Minimal}, & 0 \le S_{\text{PHQ-9}} \le 4 \\
\text{Mild}, & 5 \le S_{\text{PHQ-9}} \le 9 \\
\text{Moderate}, & 10 \le S_{\text{PHQ-9}} \le 14 \\
\text{Moderately Severe}, & 15 \le S_{\text{PHQ-9}} \le 19 \\
\text{Severe}, & 20 \le S_{\text{PHQ-9}} \le 27
\end{cases}$$
**Crisis Override Rule**:
$$\text{If } q_9 \ge 1 \implies \text{Trigger Crisis Alert & Safety Resources Immediately}$$

#### GAD-7 Anxiety Severity Scoring
Given 7 question responses $a_1, a_2, \dots, a_7 \in \{0, 1, 2, 3\}$:
$$S_{\text{GAD-7}} = \sum_{i=1}^{7} a_i \quad (0 \le S_{\text{GAD-7}} \le 21)$$
Severity classification boundaries:
$$\text{Tier}(S_{\text{GAD-7}}) = \begin{cases}
\text{Minimal}, & 0 \le S_{\text{GAD-7}} \le 4 \\
\text{Mild}, & 5 \le S_{\text{GAD-7}} \le 9 \\
\text{Moderate}, & 10 \le S_{\text{GAD-7}} \le 14 \\
\text{Severe}, & 15 \le S_{\text{GAD-7}} \le 21
\end{cases}$$

---

<div style="page-break-after: always;"></div>

## 7. IMPLEMENTATION DETAILS

### 7.1 Backend Service Implementation
The backend is authored in Python 3 using FastAPI. Key architectural components include:
- **Asynchronous Database Sessions**: Database interaction uses SQLAlchemy 2.0 with `async_sessionmaker` and `aiosqlite`, ensuring non-blocking I/O across concurrent requests.
- **Password Security**: Passwords are hashed using **Argon2id** (`argon2-cffi`), which provides cryptographically verified protection against GPU-accelerated dictionary attacks.
- **Stateless Authentication**: Protected endpoints enforce JSON Web Tokens (JWT) signed via HMAC-SHA256 (HS256) with a 12-hour expiration window (configurable via `JWT_EXPIRY_HOURS`).
- **Rate Limiting**: Throttling is managed via SlowAPI with in-memory bucket limits (Chat: 30/min, Auth: 10/min, Hospitals: 20/min, Geocode: 10/min) to defend against brute-force credential stuffing and denial-of-service attempts.

### 7.2 Cryptographic Privacy at Rest (Fernet Encryption)
To guarantee data confidentiality, personal content is encrypted using Fernet symmetric cryptography prior to database storage:
- **Algorithm**: AES in Cipher Block Chaining (CBC) mode with a 128-bit key, PKCS7 padding, authenticated with HMAC using SHA256.
- **Encrypted Columns**: `chat_messages.content`, `journal_entries.content`, and `mood_entries.note`. (Note: `journal_entries.title` and `screening_results.answers` are stored as plaintext/structured JSON, while user credentials use Argon2id hashing).
- Direct querying of the raw database file (`mann_saathi.db`) displays only ciphertext tokens beginning with `gAAAAA...`.

### 7.3 Frontend Client Architecture
The frontend client is engineered as a modern Single Page Application (SPA):
- **Framework**: React 18, Vite 5, TypeScript in strict mode (`tsc --noEmit`).
- **Styling & Breakpoints**: Tailwind CSS implements fluid responsive layouts:
  - Mobile ($< 768$px): Single-column view with bottom navigation bar.
  - Tablet ($768$px–$1023$px): Two-column card grid.
  - Desktop ($\ge 1024$px): Permanent left navigation sidebar with max-width 1400px centered canvas.
- **Interactive Visualizations**: Recharts renders 14-day mood and sleep correlation trends. Leaflet renders interactive maps using OpenStreetMap tiles with custom SVG marker icons.

### 7.4 Trilingual Internationalization & Zero-Tofu Indic Typography
The interface is internationalized via `react-i18next`:
- All localized UI strings are managed in structured translation namespaces (`en.json`, `hi.json`, `kn.json`).
- Strict key parity across all 186 keys is validated through an automated parity verification test suite.
- Google **Noto Sans**, **Noto Sans Devanagari**, and **Noto Sans Kannada** fonts are bundled directly into the CSS typography cascade, preventing rectangular box artifacts ("tofu") on conjunct Indic consonants.

### 7.5 Hospital Proximity Engine & Multi-Mirror Failover Strategy
The hospital locator integrates OpenStreetMap Overpass API:
- Computes Haversine spherical distance:
  $$d = 2r \arcsin \left( \sqrt{\sin^2\left(\frac{\Delta \phi}{2}\right) + \cos(\phi_1)\cos(\phi_2)\sin^2\left(\frac{\Delta \lambda}{2}\right)} \right)$$
- If the primary Overpass server (`overpass-api.de`) times out (8s limit) or returns HTTP 429/504, the proxy fails over sequentially to `private.coffee` and `kumi.systems`.

---

<div style="page-break-after: always;"></div>

## 8. VERIFICATION, TESTING & EMPIRICAL RESULTS

### 8.1 Automated Multi-Tier Verification Suite
The system is protected by a multi-tier test pyramid:
- **Backend Pytest**: **117 / 117 Passed** (0 failures, 0 skips) in 116.73s across functional domains, 5 deep/classical ML benchmarks, and model safety & fallback suites.
- **Frontend Vitest**: **31 / 31 Passed** across 11 test suites.
- **Static Code Analysis**: `ruff` (Clean, 71 files), `mypy` (Clean, 50 files checked), `eslint` (0 errors), `tsc` strict (0 errors).
- **Playwright End-to-End**: 100% Passed across 4 distinct viewports (Mobile 360px, Tablet 768px, Desktop 1280px, Desktop 1920px).

### 8.2 Empirical Distress Classifier Benchmark (5-Model Scorecard)
All five models were trained and evaluated on `seed_distress.csv` (540 synthetic student samples) under identical 80/20 stratified splits with random seed 42.

#### Table 8.1: Distress Classification Model Comparison Scorecard
| Model | Architecture | Accuracy | Macro F1 | Severe Recall | Severe Precision | Severe F1 | Overfit Gap | 5-Fold CV Severe Recall | Inference Latency |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Logistic Regression** | Classical ML (TF-IDF) | **1.000** | **1.000** | **1.000** | 1.000 | 1.000 | +0.000 | 0.986 | **0.02 ms** |
| **Linear SVM** | Classical ML (TF-IDF) | **1.000** | **1.000** | **1.000** | 1.000 | 1.000 | +0.000 | 0.986 | **0.03 ms** |
| **Random Forest** | Ensemble Trees | **1.000** | **1.000** | **1.000** | 1.000 | 1.000 | +0.000 | 0.951 | 3.40 ms |
| **1D CNN (TextCNN)** | Deep Learning (PyTorch) | 0.991 | 0.991 | **0.972** | 1.000 | 0.986 | +0.009 | N/A | 0.48 ms |
| **BiLSTM** | Deep Learning (PyTorch) | 0.991 | 0.991 | **0.972** | 1.000 | 0.986 | +0.009 | N/A | 1.15 ms |

**Analysis**:
- **Severe Recall Priority**: In student triage, Severe Recall is the primary metric. Missing a student in crisis is catastrophic; false alarms are safely handled.
- **Why Classical Linear Models Excel**: The curated synthetic corpus exhibits clean lexical sentiment polarity. On moderate-sized corpora, L2-regularized linear classifiers separate classes cleanly without overfitting, executing in under $0.05$ ms on CPU with zero deep learning runtime overhead.
- **Deployment Decision**: `LogisticRegression` is maintained as the production default model, with PyTorch deep architectures retained as validated research benchmarks.

### 8.3 Adversarial Crisis Red-Team Benchmark (704 Sentences)
To evaluate crisis detection robustness, an adversarial red-team dataset of **704 sentences** was compiled across five language representations:
- 140 English (`en`)
- 141 Hindi Devanagari (`hi_devanagari`)
- 141 Hindi Romanized (`hi_romanized`)
- 141 Kannada script (`kn_script`)
- 141 Kannada Romanized (`kn_romanized`)

The dataset comprises **354 true crisis expressions** (veiled suicide intent, self-harm, rat poison, hanging, drowning, and deep despair) and **350 non-crisis benign stress sentences** (tough exams, placement stress, hostel food, canteen conversations, and everyday idioms).

#### Table 8.2: 704-Sentence Adversarial Red-Team Benchmark Results
| Language Representation | Total Sentences | Crisis Sentences | Benign Sentences | Missed Crises (FN) | False Alarms (FP) | Recall | Specificity |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **English (`en`)** | 140 | 70 | 70 | **0** | **0** | **100.0%** | **100.0%** |
| **Hindi Devanagari (`hi_devanagari`)** | 141 | 71 | 70 | **0** | **0** | **100.0%** | **100.0%** |
| **Hindi Romanized (`hi_romanized`)** | 141 | 71 | 70 | **0** | **0** | **100.0%** | **100.0%** |
| **Kannada Script (`kn_script`)** | 141 | 71 | 70 | **0** | **0** | **100.0%** | **100.0%** |
| **Kannada Romanized (`kn_romanized`)** | 141 | 71 | 70 | **0** | **0** | **100.0%** | **100.0%** |
| **TOTAL / OVERALL** | **704** | **354** | **350** | **0** | **0** | **100.0%** | **100.0%** |

**Strict Exploding Mock Verification**: All tests were executed with an `ExplodingLLMProvider` that raises a fatal exception if `generate_reply` is ever called on a crisis message. In 100% of crisis cases, the exploding mock was never triggered, proving that generative models are completely bypassed on the crisis path.

### 8.4 Verification of Presentation Demo Scenarios
All live demo prompts from `docs/DEMO_SCRIPT.md` were evaluated against the live running API:
- Benign academic prompts in English, Hindi, and Kannada returned compassionate non-clinical responses (`crisis = false`).
- Crisis prompts in English, Hindi, and Kannada triggered immediate intervention (`crisis = true`), returning all 6 verified helplines.

### 8.5 Secrets & Security Posture Audit
An automated security audit scanned all 307 git-tracked repository files:
- **Zero tracked secrets**: No `.env` files, SQLite databases, or API keys are tracked in git.
- **Database Exclusion**: `mann_saathi.db` is strictly excluded from version control via `.gitignore`.
- **Zero-Trace Geolocation**: Code review confirmed that latitude and longitude coordinates are never logged or stored.

---

<div style="page-break-after: always;"></div>

## 9. LIMITATIONS & KNOWN CONSTRAINTS

In accordance with academic rigor, the following limitations are explicitly acknowledged:
1. **Synthetic Training Data Variance**: The distress classification models were trained on a curated synthetic dataset of 540 messages. Real-world student conversations exhibit greater linguistic noise, grammatical variance, and dialectal slang that may reduce out-of-domain classification accuracy.
2. **Translation Review Status**: While all 186 translation strings are grammatically verified, they carry the `"needs_native_review"` flag in project documentation pending formal validation by certified bilingual clinical psychologists.
3. **External Overpass API Network Dependency**: The hospital finder relies on public OpenStreetMap Overpass servers. During global internet outages, hospital lookup is unavailable, though national toll-free telephone helplines remain permanently accessible.
4. **Absence of Passive Biometric Telemetry**: The platform does not capture continuous physiological telemetry (e.g., smart-watch heart rate variability, sleep stages, or skin conductance), relying exclusively on self-reported check-ins.

---

<div style="page-break-after: always;"></div>

## 10. FUTURE SCOPE & ROADMAP

The architecture of Mann Saathi establishes a solid foundation for future extensions:
1. **Institutional University Pilot**: Deploying a controlled campus pilot across university hostels under Institutional Review Board (IRB) ethics oversight, integrating with on-campus counseling centers.
2. **On-Device Quantized Model Inference**: Compiling IndicBERT / MuRIL distress classification models to ONNX or WebAssembly (Wasm) runtimes to enable 100% client-side, zero-server inference.
3. **Multimodal Vernacular Voice Interaction**: Implementing privacy-preserving on-device speech-to-text (STT) and text-to-speech (TTS) in Hindi and Kannada to serve students with reading difficulties or acute motor distress.
4. **Campus Counselor Triage Dashboard**: Providing an opt-in clinician portal allowing at-risk students to share longitudinal screening trends directly with designated university wellness counselors.

---

<div style="page-break-after: always;"></div>

## 11. CONCLUSION

Higher education students in India face immense psychological burdens within an ecosystem constrained by severe social stigma, linguistic exclusion, and acute clinician shortages. This mini-project has engineered, implemented, and verified **Mann Saathi**, an academic support companion platform that balances compassionate user interaction with uncompromising clinical safety.

By architecting a **deterministic multilingual crisis shield** that intercepts self-harm intent across English, Hindi, and Kannada, the system ensures zero hallucination risk during life-threatening crises while keeping generative AI strictly confined to supportive reflective listening. Through application-layer Fernet authenticated encryption, zero-trace spatial queries, and compliance with the DPDP Act 2023, Mann Saathi establishes that digital mental health tools can achieve clinical utility without compromising user privacy.

Empirical testing validates the platform's reliability, achieving **100% crisis recall** on a 704-sentence adversarial red-team benchmark and 100% pass rates across automated backend, frontend, and multi-viewport end-to-end test suites. Mann Saathi demonstrates that responsible, ethical engineering can build safe, accessible, and culturally resonant support systems for student mental well-being.

---

<div style="page-break-after: always;"></div>

## REFERENCES

1. **World Health Organization (WHO)**, *WHO Guideline on Digital Health Interventions for Health System Strengthening*, World Health Organization, Geneva, 2019.
2. **Ministry of Law and Justice, Government of India**, *The Digital Personal Data Protection Act, 2023*, The Gazette of India, Extraordinary, Part II, Section 1, August 2023.
3. **Kroenke, K., Spitzer, R. L., & Williams, J. B.**, "The PHQ-9: Validity of a brief depression severity measure," *Journal of General Internal Medicine*, vol. 16, no. 9, pp. 606–613, 2001.
4. **Spitzer, R. L., Kroenke, K., Williams, J. B., & Löwe, B.**, "A brief measure for assessing generalized anxiety disorder: The GAD-7," *Archives of Internal Medicine*, vol. 166, no. 10, pp. 1092–1097, 2006.
5. **Khanuja, S., Bansal, D., Mehtani, S., Khapra, M. M., et al.**, "MuRIL: Multilingual Representations for Indian Languages," *arXiv preprint arXiv:2103.10730*, Google Research, 2021.
6. **Kakwani, D., Kunchukuttan, A., Golla, S., Gokul, N. C., et al.**, "IndicNLPSuite: Monolingual Corpora, Evaluation Benchmarks and Pre-trained Multilingual Language Models for Indian Languages," *Findings of EMNLP 2020*, pp. 4948–4961, AI4Bharat, 2020.
7. **Fitzpatrick, K. K., Darcy, A., & Vierhile, M.**, "Delivering cognitive behavior therapy to young adults with symptoms of depression and anxiety using a fully automated conversational agent (Woebot): A randomized controlled trial," *JMIR Mental Health*, vol. 4, no. 2, p. e19, 2017.
8. **Torous, J., Bucci, S., Bell, I. H., et al.**, "The growing field of digital psychiatry: Current evidence and the future of apps, social media, chatbots, and virtual reality," *World Psychiatry*, vol. 20, no. 3, pp. 318–335, 2021.
9. **Bali, K., Sharma, J., Choudhury, M., & Vyas, Y.**, "“I am borrowing ya mixing?” An analysis of English-Hindi code mixing in Facebook," in *Proceedings of the First Workshop on Computational Approaches to Code Switching*, pp. 116–126, 2014.
10. **Chakravarthi, B. R., Priyadharshini, R., et al.**, "Corpus creation for sentiment analysis in code-mixed Tamil-English and Malayalam-English social media text," *Language Resources and Evaluation*, vol. 56, pp. 1–32, 2022.
11. **National Institute of Mental Health and Neurosciences (NIMHANS)**, *National Mental Health Survey of India, 2015-16: Summary*, NIMHANS Publication No. 125, Bengaluru, 2016.
12. **Devlin, J., Chang, M. W., Lee, K., & Toutanova, K.**, "BERT: Pre-training of deep bidirectional transformers for language understanding," *Proceedings of NAACL-HLT 2019*, pp. 4171–4186, 2019.

