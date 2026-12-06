# SuperApp — Local Markdown-to-PDF & Modular Mini-App Suite

A self-contained **iOS-styled web app** backed by a modular Python HTTP server (`server.py`, `routes/`, `services/`) and a zero-build vanilla JS frontend (`index.html`, `app.js`). Convert pasted or uploaded **Markdown (`.md`)** into clean A4 **PDFs** via `fpdf2`, save a copy locally to `backend/output/`, and download directly in your browser.

## Who This Is For

- **Non-Developers & Writers:** Turn Markdown drafts into **work reports**, **resumes/CVs**, **books/chapters**, **notes**, or **proposals** right on mobile or desktop without cloud uploads.
- **Developers:** Extend `routes/` and `services/` on the backend and `app.js` on the frontend to add new mini-apps.

## Project Structure & Frontend Discovery

```text
MD_TO_PDF_Convertor/
├── README.md
├── run.sh
├── backend/
│   ├── server.py
│   ├── routes/
│   │   └── pdf_routes.py
│   ├── services/
│   │   └── pdf_service.py
│   └── output/
└── frontend/
    ├── index.html
    └── app.js

 * Always cd into the project root folder before starting the app so relative paths and run.sh resolve cleanly.
 * backend/server.py automatically discovers frontend/ (../frontend relative to backend/, with fallback paths and an optional SUPERAPP_FRONTEND_DIR environment variable override) and verifies index.html is present on startup.
Setup & Running (iOS a-Shell, Android Shell, Desktop)
 * iOS a-Shell: Open a-Shell, cd to the project folder, set up/activate .venv, install fpdf2 (pip install fpdf2), run sh run.sh or python3 -u backend/server.py (using single-threaded HTTPServer), and open http://127.0.0.1:8080/app/ in Safari.
 * Android Shell (e.g., Termux): Install Python + pip, cd to the project folder, set up .venv and pip install fpdf2, run sh run.sh, ./run.sh, or python3 -u backend/server.py, and open http://127.0.0.1:8080/app/ in your browser.
 * Desktop (macOS, Linux, Windows): cd to the project folder, create .venv, install fpdf2, run sh run.sh or ./run.sh (macOS/Linux/Git Bash) or python -u backend/server.py (PowerShell), and visit http://127.0.0.1:8080/app/.
Output & Troubleshooting
 * Converted PDFs are saved to backend/output/<filename>.pdf and sent as browser downloads.
 * Make sure you are inside the repository root (cd <repo-folder>) before running sh run.sh or python3 -u backend/server.py.
 * If you see Errno 48 (port in use) or a Python thread-state crash in a-Shell, close/reopen a-Shell or use a fresh port/tab before starting again.

