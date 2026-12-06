const view = document.getElementById("app-view");
function setRoute(route) {
  document.querySelectorAll(".nav-pill").forEach(b => b.classList.toggle("active", b.dataset.route === route));
  location.hash = route;
  if (route === "pdf") renderPdf(); else renderHome();
}
window.navigate = setRoute;
async function renderHome() {
  view.innerHTML = "<div class=card><h2>SuperApp Home</h2><p id=health>Checking /api/health...</p><button class=button onclick=navigate('pdf')>Open MD &rarr; PDF</button></div>";
  try {
    const r = await fetch("/api/health");
    const d = await r.json();
    document.getElementById("health").textContent = "Backend: " + d.status + " | Modules: " + (d.apps || []).join(", ");
  } catch (e) {
    document.getElementById("health").textContent = "Health check failed: " + e.message;
  }
}
function renderPdf() {
  view.innerHTML = "<div class=card><h2>Markdown to PDF</h2><input id=pdf-title class=input placeholder='Document title (e.g. my-resume)' value='document'><input id=pdf-file type=file accept='.md,.markdown,.txt,text/markdown,text/plain' class=input><textarea id=pdf-md class=textarea placeholder='# Heading\n\nPaste Markdown here or pick a .md file above...'></textarea><button id=pdf-btn class=button onclick=convertMdToPdf()>Convert &amp; Download PDF</button><div id=pdf-status class=status></div></div>";
  document.getElementById("pdf-file").addEventListener("change", async (ev) => {
    const f = ev.target.files && ev.target.files[0];
    if (!f) return;
    document.getElementById("pdf-md").value = await f.text();
    const base = f.name.replace(/\.(md|markdown|txt)$/i, "");
    if (base) document.getElementById("pdf-title").value = base;
  });
}
window.convertMdToPdf = async function() {
  const status = document.getElementById("pdf-status");
  const btn = document.getElementById("pdf-btn");
  const md = document.getElementById("pdf-md").value;
  const title = (document.getElementById("pdf-title").value || "document").trim();
  if (!md.trim()) { status.textContent = "Please paste Markdown or choose a file first."; return; }
  btn.disabled = true; status.textContent = "Generating PDF...";
  try {
    const r = await fetch("/api/convert/md-to-pdf", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ markdown: md, title }) });
    if (!r.ok) { const err = await r.text(); throw new Error(err || ("HTTP " + r.status)); }
    const blob = await r.blob();
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url; a.download = title + ".pdf";
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 4000);
    status.textContent = "PDF ready: " + title + ".pdf";
  } catch (e) {
    status.textContent = "Error: " + e.message;
  } finally {
    btn.disabled = false;
  }
}
setRoute((location.hash || "#home").replace(/^#/, ""));
