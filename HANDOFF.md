# Handoff (updated 11-11-2026)

STATUS
- Phases 0 to 6 are DONE: plan, backend, safety/ML pipeline, data content, hospital finder, frontend, desktop responsive redesign, testing and documents.
- QA_REPORT.md, ARCHITECTURE.md and README.md should exist. I must read QA_REPORT.md and check for any item marked fail.
- Phase 6 was run with Gemini 3.8 Flash High, so it still needs an independent re-check with Opus 4.6 or Sonnet 4.6.

HOW TO RUN (Windows, PowerShell)
- Backend tests: cd "D:\MINI PROJECT 11\backend"; .\.venv\Scripts\pytest.exe -v
- Frontend tests: cd "D:\MINI PROJECT 11\frontend"; npm run test
- E2E: cd "D:\MINI PROJECT 11\frontend"; node test_all_viewports.cjs
- Backend: cd "D:\MINI PROJECT 11\backend"; .\run.ps1
- Frontend: cd "D:\MINI PROJECT 11\frontend"; npm run dev -- --host 127.0.0.1 --port 5173
- App: http://localhost:5173  API docs: http://localhost:8000/docs

DECISIONS ALREADY MADE
- MuRIL fallback if IndicBERT is unavailable. Leaflet map optional. No Docker. LSTM/CNN comparison NOT yet added.
- Windows / PowerShell only. Python venv in backend/.venv. No Makefile.
- Only these helplines: Tele-MANAS 14416 / 1-800-891-4416, KIRAN 1800-599-0019, iCall 9152987821, Vandrevala 9999 666 555, NIMHANS 080-46110007, 112.

STILL TO DO
1. Independent re-verification of everything with Opus 4.6 (or Sonnet 4.6).
2. Final safety review of the crisis detection (Hindi and Kannada indirect phrases).
3. LSTM and CNN models added to the ML comparison for the report.
4. Native Hindi and Kannada speaker review of app text, PHQ-9/GAD-7 translations and crisis messages.
5. Re-check helpline numbers right before the presentation.
6. Update the PPT: results, screenshots, model comparison table.

SECRETS
- .env holds GEMINI_API_KEY and ENCRYPTION_KEY. Never commit or share.