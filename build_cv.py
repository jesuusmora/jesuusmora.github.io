"""Genera el CV en HTML (A4), PDF (Edge headless), DOCX (python-docx) y texto plano.

Uso:  py tools/build_cv.py
Edita el contenido en tools/cv_data.py (español) y tools/cv_data_en.py (inglés),
nunca en los archivos generados.
"""
import html
import shutil
import subprocess
import tempfile
from pathlib import Path

import pymupdf
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

import cv_data
import cv_data_en

D = cv_data  # se cambia en main() para cada idioma

ROOT = Path(__file__).resolve().parent.parent
CV = ROOT / "cv"
BASE = "CV_Jesus_Mora_Perez_de_Leon"
EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]
ACCENT_HEX = "1F3A5F"

CSS = """
@page { size: A4; margin: 1.6cm 1.7cm 1.6cm 1.7cm; }
* { box-sizing: border-box; }
html { background: #e9ebee; }
body { font-family: Calibri, Carlito, Arial, sans-serif; font-size: 10.5pt; line-height: 1.32; color: #16191d;
       max-width: 21cm; margin: 0 auto; background: #fff; padding: 1.6cm 1.7cm; }
@media print { html { background: #fff; } body { padding: 0; max-width: none; } }
a { color: #1f3a5f; text-decoration: none; }
header.top { display: flex; gap: 0.6cm; align-items: flex-start; }
header.top .id { flex: 1; }
header.top img { width: 3cm; height: 3.75cm; object-fit: cover; border-radius: 3px; }
h1 { font-size: 20pt; margin: 0 0 2pt; color: #0f1720; letter-spacing: 0.2pt; }
.titular { font-size: 11.5pt; font-weight: bold; color: #1f3a5f; margin: 0 0 5pt; }
.contacto p { margin: 0 0 1pt; }
h2 { font-size: 13pt; color: #1f3a5f; margin: 11pt 0 4pt; padding-bottom: 2pt; border-bottom: 1px solid #b9c4d0;
     break-after: avoid; }
h3 { font-size: 10.5pt; margin: 0; font-weight: normal; }
h3 strong { font-weight: bold; }
.bloque { margin: 0 0 6pt; break-inside: avoid; }
ul { margin: 2pt 0 0; padding-left: 14pt; }
li { margin: 0 0 1pt; }
p { margin: 0 0 3pt; }
.comp p { margin: 0 0 2.5pt; }
.f { white-space: nowrap; }
"""


def esc(s):
    return html.escape(s, quote=True)


def segs_html(segs):
    out = []
    for s in segs:
        out.append(f'<a href="{esc(s[0])}">{esc(s[1])}</a>' if isinstance(s, tuple) else esc(s))
    return "".join(out)


def segs_text(segs):
    return "".join(s[1] if isinstance(s, tuple) else s for s in segs)


# ---------------------------------------------------------------- HTML
def render_html(v, foto):
    V = D.VARIANTES[v]
    S = D.ETIQUETAS["secciones"]
    comp = D.competencias()
    parts = [f"""<!doctype html>
<html lang="{D.ETIQUETAS['lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CV {esc(D.NOMBRE)} – {esc(V['titulo'])}</title>
<meta name="author" content="{esc(D.NOMBRE)}">
<style>{CSS}</style></head><body>
<header class="top"><div class="id">
<h1>{esc(D.NOMBRE)}</h1>
<p class="titular">{esc(V['titular'])}</p>
<div class="contacto">"""]
    parts += [f"<p>{segs_html(l)}</p>" for l in D.contacto()]
    parts.append("</div></div>")
    if foto:
        parts.append(f'<img src="../img/foto.webp" alt="{esc(D.ETIQUETAS['foto_alt'])} {esc(D.NOMBRE)}">')
    parts.append("</header>")

    parts.append(f"<h2>{S[0]}</h2><p>{esc(V['perfil'])}</p>")

    parts.append(f"<h2>{S[1]}</h2>")
    for e in D.experiencia(v):
        parts.append(f'<div class="bloque"><h3><strong>{esc(e["cargo"])}</strong> · {esc(e["empresa"])} · '
                     f'{esc(e["ciudad"])} · <span class="f">{esc(e["fechas"])}</span></h3><ul>'
                     + "".join(f"<li>{esc(b)}</li>" for b in e["vinetas"]) + "</ul></div>")

    parts.append(f"<h2>{S[2]}</h2>")
    for f in D.FORMACION:
        parts.append(f'<div class="bloque"><h3><strong>{esc(f["titulo"])}</strong> · {esc(f["centro"])} · '
                     f'{esc(f["ciudad"])} · <span class="f">{esc(f["fechas"])}</span></h3></div>')

    parts.append(f'<h2>{S[3]}</h2><div class="comp">')
    for k in V["orden_competencias"]:
        t, body = comp[k]
        parts.append(f"<p><strong>{esc(t)}:</strong> {esc(body)}</p>")
    parts.append("</div>")

    parts.append(f"<h2>{S[4]}</h2>")
    for p in D.PROYECTOS:
        parts.append(f'<div class="bloque"><h3><strong>{esc(p["titulo"])}</strong> · {esc(p["tipo"])} · '
                     f'<span class="f">{esc(p["fechas"])}</span></h3><ul>'
                     + "".join(f"<li>{esc(b)}</li>" for b in p["vinetas"])
                     + f'<li>{D.ETIQUETAS["enlace"]}: <a href="{esc(p["url"])}">{esc(p["url"])}</a></li></ul></div>')

    parts.append(f"<h2>{S[5]}</h2><ul>" + "".join(f"<li>{esc(i)}</li>" for i in D.IDIOMAS) + "</ul>")
    parts.append(f"<h2>{S[6]}</h2><ul>" + "".join(f"<li>{esc(i)}</li>" for i in D.ADICIONAL) + "</ul>")
    parts.append("</body></html>\n")
    return "\n".join(parts)


# ---------------------------------------------------------------- TEXTO PLANO
def render_txt(v):
    V = D.VARIANTES[v]
    S = [s.upper() for s in D.ETIQUETAS["secciones"]]
    comp = D.competencias()
    L = [D.NOMBRE.upper(), V["titular"], ""]
    L += [segs_text(l) for l in D.contacto()]
    L += ["", S[0], V["perfil"], "", S[1]]
    for e in D.experiencia(v):
        L.append(f"{e['cargo']} · {e['empresa']} · {e['ciudad']} · {e['fechas']}")
        L += [f"- {b}" for b in e["vinetas"]]
        L.append("")
    L.append(S[2])
    L += [f"{f['titulo']} · {f['centro']} · {f['ciudad']} · {f['fechas']}" for f in D.FORMACION]
    L += ["", S[3]]
    L += [f"{comp[k][0]}: {comp[k][1]}" for k in V["orden_competencias"]]
    L += ["", S[4]]
    for p in D.PROYECTOS:
        L.append(f"{p['titulo']} · {p['tipo']} · {p['fechas']}")
        L += [f"- {b}" for b in p["vinetas"]]
        L.append(f"- {D.ETIQUETAS['enlace']}: {p['url']}")
    L += ["", S[5]] + [f"- {i}" for i in D.IDIOMAS]
    L += ["", S[6]] + [f"- {i}" for i in D.ADICIONAL]
    return "\n".join(L)


# ---------------------------------------------------------------- DOCX
def add_link(par, url, text):
    r_id = par.part.relate_to(url, RT.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    col = OxmlElement("w:color")
    col.set(qn("w:val"), ACCENT_HEX)
    rpr.append(col)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rpr.append(u)
    run.append(rpr)
    t = OxmlElement("w:t")
    t.text = text
    t.set(qn("xml:space"), "preserve")
    run.append(t)
    h.append(run)
    par._p.append(h)


def style_font(style, size, bold=None, color=None):
    style.font.name = "Calibri"
    style.font.size = Pt(size)
    rpr = style.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(a), "Calibri")
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        rf.attrib.pop(qn(a), None)
    if bold is not None:
        style.font.bold = bold
    if color:
        style.font.color.rgb = RGBColor.from_string(color)


def render_docx(v, out):
    V = D.VARIANTES[v]
    S = D.ETIQUETAS["secciones"]
    comp = D.competencias()
    doc = Document()
    for s in doc.sections:
        s.page_height, s.page_width = Cm(29.7), Cm(21)
        s.top_margin = s.bottom_margin = Cm(1.6)
        s.left_margin = s.right_margin = Cm(1.8)
    st = doc.styles
    style_font(st["Normal"], 10.5)
    st["Normal"].paragraph_format.space_after = Pt(2)
    style_font(st["Title"], 20, True, "0F1720")
    style_font(st["Heading 1"], 13, True, ACCENT_HEX)
    style_font(st["Heading 2"], 10.5, True, "16191D")
    style_font(st["List Bullet"], 10.5)
    st["Heading 1"].paragraph_format.space_before = Pt(10)
    st["Heading 1"].paragraph_format.space_after = Pt(3)
    st["Heading 2"].paragraph_format.space_before = Pt(5)
    st["Heading 2"].paragraph_format.space_after = Pt(1)
    st["Title"].paragraph_format.space_after = Pt(2)
    # quitar borde inferior que trae el estilo Title por defecto
    ppr = st["Title"].element.find(qn("w:pPr"))
    if ppr is not None and ppr.find(qn("w:pBdr")) is not None:
        ppr.remove(ppr.find(qn("w:pBdr")))

    doc.add_paragraph(D.NOMBRE, style="Title")
    p = doc.add_paragraph()
    r = p.add_run(V["titular"])
    r.bold = True
    r.font.color.rgb = RGBColor.from_string(ACCENT_HEX)
    for line in D.contacto():
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        for s in line:
            if isinstance(s, tuple):
                add_link(p, s[0], s[1])
            else:
                p.add_run(s)

    doc.add_heading(S[0], level=1)
    doc.add_paragraph(V["perfil"])

    doc.add_heading(S[1], level=1)
    for e in D.experiencia(v):
        doc.add_heading(f"{e['cargo']} · {e['empresa']} · {e['ciudad']} · {e['fechas']}", level=2)
        for b in e["vinetas"]:
            doc.add_paragraph(b, style="List Bullet")

    doc.add_heading(S[2], level=1)
    for f in D.FORMACION:
        doc.add_heading(f"{f['titulo']} · {f['centro']} · {f['ciudad']} · {f['fechas']}", level=2)

    doc.add_heading(S[3], level=1)
    for k in V["orden_competencias"]:
        p = doc.add_paragraph()
        p.add_run(comp[k][0] + ": ").bold = True
        p.add_run(comp[k][1])

    doc.add_heading(S[4], level=1)
    for pr in D.PROYECTOS:
        doc.add_heading(f"{pr['titulo']} · {pr['tipo']} · {pr['fechas']}", level=2)
        for b in pr["vinetas"]:
            doc.add_paragraph(b, style="List Bullet")
        p = doc.add_paragraph(style="List Bullet")
        p.add_run(D.ETIQUETAS["enlace"] + ": ")
        add_link(p, pr["url"], pr["url"])

    doc.add_heading(S[5], level=1)
    for i in D.IDIOMAS:
        doc.add_paragraph(i, style="List Bullet")
    doc.add_heading(S[6], level=1)
    for i in D.ADICIONAL:
        doc.add_paragraph(i, style="List Bullet")

    cp = doc.core_properties
    cp.title = f"CV {D.NOMBRE} – {V['titulo']}"
    cp.author = D.NOMBRE
    cp.subject = V["titular"]
    cp.keywords = "CV, " + V["titular"].replace(" · ", ", ")
    cp.language = D.ETIQUETAS["lang_docx"]
    doc.save(out)


# ---------------------------------------------------------------- PDF
def edge_exe():
    for p in EDGE_CANDIDATES:
        if p.exists():
            return p
    raise SystemExit("No se encontró Microsoft Edge ni Google Chrome")


def print_pdf(html_path, pdf_path, title, subject):
    profile = tempfile.mkdtemp(prefix="edge-cv-")
    tmp_pdf = Path(profile) / "out.pdf"
    try:
        subprocess.run([str(edge_exe()), "--headless=new", "--disable-gpu", "--no-first-run",
                        f"--user-data-dir={profile}", "--no-pdf-header-footer",
                        "--print-to-pdf-no-header", f"--print-to-pdf={tmp_pdf}",
                        html_path.resolve().as_uri()],
                       check=True, timeout=180, capture_output=True)
        doc = pymupdf.open(tmp_pdf)
        doc.set_metadata({"title": title, "author": D.NOMBRE, "subject": subject,
                          "keywords": subject.replace(" · ", ", "), "creator": "build_cv.py",
                          "producer": "Microsoft Edge + PyMuPDF"})
        doc.save(pdf_path, garbage=3, deflate=True)
        pages = doc.page_count
        doc.close()
        return pages
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def build(mod):
    """Genera todos los archivos de un idioma (mod = cv_data o cv_data_en)."""
    global D
    D = mod
    E = D.ETIQUETAS
    txt_all = []
    for v, V in D.VARIANTES.items():
        for foto in (False, True):
            name = f"cv-{V['slug']}{'-confoto' if foto else ''}{E['slug_sufijo']}.html"
            hp = CV / name
            hp.write_text(render_html(v, foto), encoding="utf-8")
            pdf = CV / f"{BASE}_{V['nombre_archivo']}{'_ConFoto' if foto else ''}{E['sufijo']}.pdf"
            n = print_pdf(hp, pdf, f"CV {D.NOMBRE} – {V['titulo']}", V["titular"])
            print(f"{pdf.name}: {n} página(s), {pdf.stat().st_size / 1024:.0f} KB")
        dx = CV / f"{BASE}_{V['nombre_archivo']}{E['sufijo']}.docx"
        render_docx(v, dx)
        print(f"{dx.name}: OK")
        txt_all.append(f"==================== {E['variante']} {V['titulo'].upper()} ====================\n\n{render_txt(v)}\n")
    (CV / E["texto_plano"]).write_text("\n\n".join(txt_all), encoding="utf-8")
    print(f"{E['texto_plano']}: OK")


def main():
    CV.mkdir(exist_ok=True)
    for mod in (cv_data, cv_data_en):
        build(mod)


if __name__ == "__main__":
    main()
