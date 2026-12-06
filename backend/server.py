import json, os
from http.server import SimpleHTTPRequestHandler, HTTPServer
from routes.pdf_routes import handle_md_to_pdf
FRONTEND_DIR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "frontend"))
class SuperAppHandler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw): super().__init__(*a, directory=FRONTEND_DIR, **kw)
    def finish(self):
        try: super().finish()
        except (BrokenPipeError, ConnectionResetError): pass
    def send_json(self, s, p):
        try:
            b = json.dumps(p).encode("utf-8")
            self.send_response(s); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
        except (BrokenPipeError, ConnectionResetError): pass
    def do_GET(self):
        if self.path == "/api/health": self.send_json(200, {"status": "ok", "apps": ["pdf-converter"]}); return
        if self.path == "/app": self.path = "/"
        elif self.path.startswith("/app/"): self.path = self.path[4:]
        try: super().do_GET()
        except (BrokenPipeError, ConnectionResetError): pass
    def do_POST(self):
        fn = {"/api/convert/md-to-pdf": handle_md_to_pdf}.get(self.path)
        fn(self) if fn else self.send_json(404, {"error": self.path})
if __name__ == "__main__":
    print("http://127.0.0.1:8080", flush=True); HTTPServer(("127.0.0.1", 8080), SuperAppHandler).serve_forever()
