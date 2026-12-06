# SuperApp — Local Markdown-to-PDF & Modular Mini-App Suite

A self-contained **iOS-styled web app** backed by a modular Python HTTP server (`server.py`, `routes/`, `services/`) and a zero-build vanilla JS frontend (`index.html`, `app.js`). Convert pasted or uploaded **Markdown (`.md`)** into clean A4 **PDFs** via `fpdf2`, save a copy locally to `backend/output/`, and download directly in your browser.

## Who This Is For

- **Non-Developers & Writers:** Turn Markdown drafts into **work reports**, **resumes/CVs**, **books/chapters**, **notes**, or **proposals** right on mobile or desktop without cloud uploads.
- **Developers:** Extend `routes/` and `services/` on the backend and `app.js` on the frontend to add new mini-apps.

## Setup & Running (iOS a-Shell, Android Shell, Desktop)

- **iOS a-Shell:** Open a-Shell, `cd` to the project folder, set up/activate `.venv`, install `fpdf2` (`pip install fpdf2`), run `python3 -u backend/server.py` (using single-threaded `HTTPServer`), and open `http://127.0.0.1:8080/app/` in Safari.
- **Android Shell (e.g., Termux):** Install Python + `pip`, set up `.venv` and `pip install fpdf2`, run `./run.sh` or `python3 -u backend/server.py`, and open `http://127.0.0.1:8080/app/` in your browser.
- **Desktop (macOS, Linux, Windows):** Create `.venv`, install `fpdf2`, run `./run.sh` (macOS/Linux/Git Bash) or `python -u backend/server.py` (PowerShell), and visit `http://127.0.0.1:8080/app/`.

## Output & Troubleshooting

- Converted PDFs are saved to `backend/output/<filename>.pdf` and sent as browser downloads.
- If you see `Errno 48` (port in use) or a Python thread-state crash in a-Shell, close/reopen a-Shell or use a fresh port/tab before starting again.
