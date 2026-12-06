import io, re
from fpdf import FPDF

def clean_text(text):
    rep = {"\u2013": "-", "\u2014": "-", "\u2018": "'", "\u2019": "'", "\u201c": "\"", "\u201d": "\"", "\u2022": "*", "\u00a0": " "}
    for k, v in rep.items():
        text = text.replace(k, v)
    return text.encode("latin-1", "replace").decode("latin-1")

def to_inline_html(text):
    text = clean_text(text)
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*(.+?)\*", r"<i>\1</i>", text)
    return text

def markdown_to_pdf_bytes(md_text):
    pdf = FPDF(format="A4")
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_margins(18, 16, 18)
    pdf.add_page()
    for raw_line in md_text.splitlines():
        line = raw_line.strip()
        if not line:
            pdf.ln(3)
            continue
        if line in ("---", "***", "___"):
            y = pdf.get_y() + 2
            pdf.set_draw_color(180, 180, 180)
            pdf.line(18, y, 192, y)
            pdf.ln(5)
        elif line.startswith("# "):
            pdf.set_font("Helvetica", "B", 20)
            pdf.set_text_color(20, 20, 20)
            pdf.multi_cell(0, 9, clean_text(line[2:].strip()))
            pdf.ln(2)
        elif line.startswith("## "):
            pdf.ln(2)
            pdf.set_font("Helvetica", "B", 13)
            pdf.set_text_color(0, 102, 204)
            pdf.multi_cell(0, 7, clean_text(line[3:].strip()))
            y = pdf.get_y()
            pdf.set_draw_color(0, 102, 204)
            pdf.line(18, y, 192, y)
            pdf.ln(3)
        elif line.startswith("### "):
            pdf.set_font("Helvetica", "B", 11)
            pdf.set_text_color(40, 40, 40)
            pdf.multi_cell(0, 6, clean_text(line[4:].strip()))
            pdf.ln(1)
        elif line.startswith(("- ", "* ")):
            pdf.set_font("Helvetica", "", 10.5)
            pdf.set_text_color(50, 50, 50)
            pdf.write_html(f"<p>-  {to_inline_html(line[2:].strip())}</p>")
            pdf.ln(1)
        else:
            pdf.set_font("Helvetica", "", 10.5)
            pdf.set_text_color(50, 50, 50)
            pdf.write_html(f"<p>{to_inline_html(line)}</p>")
            pdf.ln(1)
    return bytes(pdf.output())
