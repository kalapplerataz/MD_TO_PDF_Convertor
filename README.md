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
