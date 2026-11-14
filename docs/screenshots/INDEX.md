# Mann Saathi — Visual Screenshot Catalog

This directory contains production-grade presentation screenshots captured at **1920×1080 (Desktop)** and **360×640 (Mobile)** across all three supported languages: **English (`en`)**, **Hindi (`hi`)**, and **Kannada (`kn`)**.

---

## 1. Desktop Screenshots (1920×1080 Full HD)

Each interface view is captured identically across English, Hindi (Devanagari), and Kannada scripts to prove localization fidelity, font rendering (Noto Sans), and responsive layout stability.

| # | Filename Pattern | Screen / Feature | Description & Presentation Purpose |
|---|---|---|---|
| **01** | `desktop_1920_{lang}_01_welcome.png` | **Welcome & Consent** | Unauthenticated landing screen displaying the informed consent modal, clinical disclaimer (*not a diagnostic device*), and trilingual language switcher. |
| **02** | `desktop_1920_{lang}_02_home.png` | **Student Dashboard** | Main dashboard showing quick-action cards, daily check-in prompt, crisis quick-access button, and sidebar navigation. |
| **03** | `desktop_1920_{lang}_03_chat.png` | **Companion Chat** | Active conversational session demonstrating CBT-grounded reflective listening and empathetic, non-judgmental guidance. |
| **04** | `desktop_1920_{lang}_04_mood_chart.png` | **Mood Tracking & Analytics** | 14-day interactive mood trend line chart with sleep correlation, energy levels, and emotion tags (e.g., Anxious, Motivated). |
| **05** | `desktop_1920_{lang}_05_journal.png` | **Reflective Journal** | Personal journaling interface with guided CBT prompts and encrypted storage verification indicators. |
| **06** | `desktop_1920_{lang}_06_resources_breathing.png` | **Self-Care & Box Breathing** | Interactive 4-4-4-4 Box Breathing visualizer tool and evidence-based psychoeducational coping guides. |
| **07** | `desktop_1920_{lang}_07_phq9_result.png` | **Clinical Screener (PHQ-9)** | Standardized 9-question depression screening result view showing severity score tier, clinical disclaimer, and recommended next steps. |
| **08** | `desktop_1920_{lang}_08_sos_modal.png` | **Emergency SOS Modal** | Deterministic crisis intervention modal displaying verified national 24/7 helplines (Tele-MANAS, KIRAN, NIMHANS, 112). |
| **09** | `desktop_1920_{lang}_09_hospitals_list.png` | **Nearby Hospital Finder** | Geolocation-driven OpenStreetMap facility list displaying nearby psychiatric clinics and emergency departments with direct call buttons. |
| **10** | `desktop_1920_{lang}_10_settings.png` | **Privacy & Data Governance** | User settings panel with language selection, dark/light theme, Data Export (JSON), and Zero-Retention Data Erasure. |

---

## 2. Mobile Screenshots (360×640 Mobile Viewport)

Captured on standard 360px mobile width to verify mobile ergonomics, bottom navigation bar, and thumb-friendly touch targets.

| Filename | Screen / Feature | Description |
|---|---|---|
| `mobile_360_home.png` | **Mobile Home Dashboard** | Compact single-column card layout with sticky bottom navigation bar. |
| `mobile_360_chat.png` | **Mobile Chat Interface** | Conversational screen optimized for one-handed mobile texting. |
| `mobile_360_sos.png` | **Mobile Emergency SOS** | High-contrast emergency modal with full-width touch targets for direct phone dialing. |

---

## 3. Video Walkthrough Backup

- **Path**: `docs/demo_backup/mann_saathi_demo_walkthrough.webm`
- **Resolution**: 1280×720 HD
- **Content**: Complete, automated end-to-end user journey recorded using Playwright: Welcome $\rightarrow$ Language Switching $\rightarrow$ Companion Chat $\rightarrow$ Mood Tracking $\rightarrow$ Emergency SOS $\rightarrow$ Hospital Search $\rightarrow$ Settings.
- **Purpose**: Offline presentation backup in case of projector, network, or live server disruptions during grading or evaluation.

