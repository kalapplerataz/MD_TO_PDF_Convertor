import json, os
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, HTTPServer
from routes.pdf_routes import handle_md_to_pdf


def resolve_frontend_dir() -> str:
    here = Path(__file__).resolve().parent
    candidates = []
    override = os.environ.get("SUPERAPP_FRONTEND_DIR", "").strip()
    if override:
        candidates.append(Path(override).expanduser())
    candidates.extend([
        here.parent / "frontend",        # Standard repo layout: <repo>/backend/server.py -> <repo>/frontend
        Path.cwd() / "frontend",         # Running from repo root
        here / "frontend",               # Flattened layout: <repo>/server.py + <repo>/frontend
        here.parent.parent / "frontend", # Nested layout fallback
    ])
    seen = set()
    checked = []
    for cand in candidates:
        resolved = cand.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        checked.append(str(resolved))
        if (resolved / "index.html").is_file():
            return str(resolved)
    raise FileNotFoundError(
        "Could not locate frontend/index.html. Checked:\n  - " + "\n  - ".join(checked)
    )


FRONTEND_DIR = resolve_frontend_dir()


class SuperAppHandler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=FRONTEND_DIR, **kw)

    def finish(self):
        try:
            super().finish()
        except (BrokenPipeError, ConnectionResetError):
            pass

    def send_json(self, s, p):
        try:
            b = json.dumps(p).encode("utf-8")
            self.send_response(s)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_GET(self):
        if self.path == "/api/health":
            self.send_json(200, {"status": "ok", "apps": ["pdf-converter"]})
            return
        if self.path == "/app":
            self.path = "/"
        elif self.path.startswith("/app/"):
            self.path = self.path[4:]
        try:
            super().do_GET()
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_POST(self):
        fn = {"/api/convert/md-to-pdf": handle_md_to_pdf}.get(self.path)
        fn(self) if fn else self.send_json(404, {"error": self.path})


if __name__ == "__main__":
    print(f"Serving frontend from: {FRONTEND_DIR}", flush=True)
    print("http://127.0.0.1:8080", flush=True)
    HTTPServer(("127.0.0.1", 8080), SuperAppHandler).serve_forever()
