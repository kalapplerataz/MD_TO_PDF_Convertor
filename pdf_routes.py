import json, os, re
from services.pdf_service import markdown_to_pdf_bytes

OUTPUT_DIR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output"))

def safe_pdf_name(raw_name):
    base = os.path.basename((raw_name or "converted").strip())
    base = re.sub(r"\.pdf$", "", base, flags=re.IGNORECASE)
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", base).strip(" ._") or "converted"
    return base + ".pdf"

def handle_md_to_pdf(handler):
    try:
        length = int(handler.headers.get("Content-Length", 0))
        raw = handler.rfile.read(length).decode("utf-8")
        data = json.loads(raw) if raw else {}
        md_text = (data.get("markdown") or "").strip()
        raw_name = data.get("filename") or data.get("title") or "converted.pdf"
        filename = safe_pdf_name(raw_name)
        if not md_text:
            handler.send_json(400, {"error": "No markdown content provided"})
            return
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        saved_path = os.path.join(OUTPUT_DIR, filename)
        pdf_bytes = markdown_to_pdf_bytes(md_text)
        with open(saved_path, "wb") as f:
            f.write(pdf_bytes)
        handler.send_response(200)
        handler.send_header("Content-Type", "application/pdf")
        handler.send_header("Content-Disposition", f"attachment; filename=\"{filename}\"")
        handler.send_header("X-Saved-Path", saved_path)
        handler.send_header("Content-Length", str(len(pdf_bytes)))
        handler.end_headers()
        handler.wfile.write(pdf_bytes)
    except Exception as e:
        handler.send_json(500, {"error": str(e)})
