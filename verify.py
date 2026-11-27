"""Verificación de los CV generados -> cv/verificacion.md

1. Extrae el texto de cada PDF (PyMuPDF, equivalente a pdftotext) y comprueba
   orden de secciones, datos de contacto, caracteres raros y metadatos.
2. Tabla de palabras clave (sí/no) por variante.
3. Comprueba que no se cuelan términos prohibidos.
"""
import re
import unicodedata
from pathlib import Path

import pymupdf
from docx import Document

import cv_data as D

ROOT = Path(__file__).resolve().parent.parent
CV = ROOT / "cv"
BASE = "CV_Jesus_Mora_Perez_de_Leon"

SECCIONES = ["Perfil profesional", "Experiencia", "Formación", "Competencias técnicas (Skills)",
             "Proyectos", "Idiomas", "Información adicional"]
OBLIGATORIOS = [D.NOMBRE, D.EMAIL, "663 251 309", "Zalamea la Real", D.WEB_PORTFOLIO, D.DRIVE, D.PIXELSBERRY]
PROHIBIDOS = ["hostel", "camarer", "junior", "proactiv", "nacimiento", "26/06/2003", "CONFIRMAR", "Certificado de notas"]

# palabra clave -> regex (insensible a mayúsculas)
KW_A = {
    "operador de cámara": r"operador de cámara",
    "cámara ENG": r"cámara eng",
    "grabación en plató y exteriores": r"grab\w* en plató y (en )?exteriores",
    "edición de vídeo": r"edición de vídeo",
    "montaje de vídeo": r"montaje de vídeo",
    "postproducción": r"postproducción",
    "Adobe Premiere Pro": r"adobe premiere pro",
    "Adobe After Effects": r"adobe after effects",
    "DaVinci Resolve": r"davinci resolve",
    "Final Cut Pro (añadida)": r"final cut pro",
    "etalonaje / corrección de color": r"etalonaje|corrección de color",
    "motion graphics": r"motion graphics",
    "Adobe Photoshop": r"adobe photoshop",
    "Adobe Illustrator": r"adobe illustrator",
    "Adobe Creative Cloud": r"creative cloud",
    "CapCut": r"capcut",
    "realización": r"realización",
    "control de realización": r"control de realización",
    "informativos": r"informativos",
    "ruedas de prensa": r"ruedas de prensa",
    "microfonía": r"microfonía",
    "captación de sonido": r"captación de sonido",
    "producción audiovisual": r"producción audiovisual",
    "contenido para redes sociales": r"contenido para redes sociales",
    "Reels": r"\breels\b",
    "TikTok": r"tiktok",
    "YouTube": r"youtube",
    "fotografía": r"fotografía",
    "retoque fotográfico": r"retoque fotográfico",
    "IA generativa": r"ia generativa",
}
KW_B = {
    "soporte técnico": r"soporte técnico",
    "soporte a usuarios": r"soporte a usuarios",
    "helpdesk": r"helpdesk",
    "resolución de incidencias": r"resolución de incidencias",
    "diagnóstico hardware y software": r"diagnóstico de hardware y software",
    "montaje y reparación de equipos": r"montaje y reparación de equipos",
    "mantenimiento preventivo y correctivo": r"mantenimiento preventivo y correctivo",
    "Windows": r"\bwindows\b",
    "Linux": r"\blinux\b",
    "instalación de sistemas operativos": r"instalación de sistemas operativos",
    "redes LAN": r"redes lan",
    "cableado": r"cableado",
    "routers": r"routers",
    "switches": r"switches",
    "Wi-Fi": r"wi-?fi",
    "TCP/IP": r"tcp/ip",
    "copias de seguridad": r"copias de seguridad",
    "Java": r"\bjava\b",
    "SQL": r"\bsql\b",
    "bases de datos": r"bases de datos",
    "desarrollo de aplicaciones multiplataforma": r"desarrollo de aplicaciones multiplataforma",
    "Git (descartado: poco o nada)": r"\bgit\b",
    "HTML/CSS": r"html/css",
    "SEO": r"\bseo\b",
    "Google Search Console": r"search console",
    "Claude Code": r"claude code",
    "Gemini": r"gemini",
    "IA generativa": r"ia generativa",
}
KW_COMUNES = {
    "trabajo en equipo": r"trabajo en equipo",
    "resolución de problemas": r"resolución de problemas",
    "capacidad de aprendizaje": r"capacidad de aprendizaje",
    "creatividad": r"creatividad",
    "disponibilidad inmediata": r"disponibilidad inmediata",
}


def norm(t):
    t = unicodedata.normalize("NFC", t)
    t = t.replace("­", "")              # guion blando
    t = re.sub(r"-\n(?=\w)", "", t)          # cortes de palabra al final de línea
    return re.sub(r"\s+", " ", t)


def pdf_text(p):
    with pymupdf.open(p) as d:
        return "\n".join(pg.get_text() for pg in d), dict(d.metadata), d.page_count


def check_pdf(p, secciones=None):
    secciones = secciones or SECCIONES
    raw, meta, pages = pdf_text(p)
    t = norm(raw)
    low = t.lower()
    out = {"pages": pages, "title": meta.get("title"), "author": meta.get("author")}
    lines = [ln.strip() for ln in raw.splitlines()]
    pos = [lines.index(s) if s in lines else -1 for s in secciones]  # títulos como línea propia
    out["secciones_presentes"] = all(x >= 0 for x in pos)
    out["orden_ok"] = out["secciones_presentes"] and pos == sorted(pos)
    out["faltan"] = [s for s in OBLIGATORIOS if s.lower() not in low]
    out["raros"] = sorted({ch for ch in raw if (ord(ch) < 32 and ch not in "\n\t\r") or ch in "�□"})
    out["prohibidos"] = [w for w in PROHIBIDOS if w.lower() in low]
    out["text"] = low
    out["inicio"] = t[:260]
    return out


def main():
    results = {}
    for v in ("Audiovisual", "IT"):
        for suf in ("", "_ConFoto"):
            results[v + suf] = check_pdf(CV / f"{BASE}_{v}{suf}.pdf")

    L = ["# Verificación de los CV", "",
         "Generado por `tools/verify.py`. El texto se extrae de los PDF con PyMuPDF, que equivale a `pdftotext`.", "",
         "## 1. Extracción de texto de los PDF", "",
         "| PDF | Páginas | Título (metadatos) | Autor | 7 secciones | Orden de lectura | Datos de contacto | Caracteres raros | Términos prohibidos |",
         "|---|---|---|---|---|---|---|---|---|"]
    for k, r in results.items():
        L.append(f"| {BASE}_{k}.pdf | {r['pages']} | {r['title']} | {r['author']} | "
                 f"{'✅' if r['secciones_presentes'] else '❌'} | {'✅' if r['orden_ok'] else '❌'} | "
                 f"{'✅' if not r['faltan'] else '❌ faltan: ' + ', '.join(r['faltan'])} | "
                 f"{'✅ ninguno' if not r['raros'] else '❌ ' + repr(r['raros'])} | "
                 f"{'✅ ninguno' if not r['prohibidos'] else '❌ ' + ', '.join(r['prohibidos'])} |")
    L += ["", "Inicio del texto extraído (variante Audiovisual):", "", "```", results["Audiovisual"]["inicio"], "```", ""]

    # DOCX
    L += ["## 2. DOCX", "", "| DOCX | Título | Autor | Heading 1 | Heading 2 | Prohibidos |", "|---|---|---|---|---|---|"]
    for v in ("Audiovisual", "IT"):
        d = Document(CV / f"{BASE}_{v}.docx")
        h1 = [p.text for p in d.paragraphs if p.style.name == "Heading 1"]
        h2 = sum(1 for p in d.paragraphs if p.style.name == "Heading 2")
        alltext = " ".join(p.text for p in d.paragraphs).lower()
        bad = [w for w in PROHIBIDOS if w.lower() in alltext]
        L.append(f"| {BASE}_{v}.docx | {d.core_properties.title} | {d.core_properties.author} | "
                 f"{'✅ ' if h1 == SECCIONES else '❌ '}{len(h1)} ({', '.join(h1)}) | {h2} | {'✅ ninguno' if not bad else '❌ ' + ', '.join(bad)} |")
    L.append("")

    # Palabras clave
    def table(title, kws):
        rows = [f"### {title}", "", "| Palabra clave | Audiovisual | IT |", "|---|---|---|"]
        cnt = {"Audiovisual": 0, "IT": 0}
        for name, rx in kws.items():
            cells = []
            for v in ("Audiovisual", "IT"):
                ok = re.search(rx, results[v]["text"]) is not None
                cnt[v] += ok
                cells.append("✅ sí" if ok else ("⏸ descartado" if "descartado" in name else "❌ no"))
            rows.append(f"| {name} | {cells[0]} | {cells[1]} |")
        rows.append(f"| **Total** | **{cnt['Audiovisual']}/{len(kws)}** | **{cnt['IT']}/{len(kws)}** |")
        return rows + [""], cnt

    L += ["## 3. Palabras clave", "",
          "⏸ = descartado a propósito (Git: \"poco o nada\"). Todo lo demás de [CONFIRMAR] está confirmado y aparece.", ""]
    summary = []
    for title, kws in (("Lista A · Audiovisual", KW_A), ("Lista B · IT / soporte técnico", KW_B), ("Comunes", KW_COMUNES)):
        rows, cnt = table(title, kws)
        L += rows
        summary.append((title, cnt, len(kws)))

    # Titular de LinkedIn
    li = (ROOT / "linkedin.md").read_text(encoding="utf-8")
    heads = re.findall(r"```\n(.+?)\n```", li)[:2]
    L += ["## 4. Titulares de LinkedIn", ""] + [f"- {len(h)} caracteres (máx. 220): {'✅' if len(h) <= 220 else '❌'}" for h in heads] + [""]

    pend = [k for k, val in D.CONFIRMAR.items() if not val]
    L += ["## 5. Términos en `False` en CONFIRMAR (no aparecen)", "", *[f"- `{k}`" for k in pend], ""]

    L += check_en()
    (CV / "verificacion.md").write_text("\n".join(L), encoding="utf-8")
    for k, r in results.items():
        print(k, r["pages"], "pág |", "orden OK" if r["orden_ok"] else "ORDEN MAL", "| faltan:", r["faltan"], "| raros:", r["raros"], "| prohibidos:", r["prohibidos"])
    for title, cnt, n in summary:
        print(f"{title}: Audiovisual {cnt['Audiovisual']}/{n} · IT {cnt['IT']}/{n}")
    print("LinkedIn headlines:", [len(h) for h in heads])


# ---------------------------------------------------------------- CV en inglés
SECCIONES_EN = ["Professional Summary", "Experience", "Education", "Technical Skills",
                "Projects", "Languages", "Additional Information"]
RESTOS_ES = ["experiencia", "formación", "enlace", "teléfono", "prácticas", "grabé", "operé", "monté",
             "curso 20", "competencias", "idiomas", "información", "perfil profesional", "disponibilidad"]
KW_EN = {
    "camera operator": r"camera operat", "video editing": r"video editing|video editor",
    "Adobe Premiere Pro": r"premiere pro", "DaVinci Resolve": r"davinci resolve", "Final Cut Pro": r"final cut pro",
    "After Effects": r"after effects", "post-production": r"post-production", "color grading": r"color grading",
    "motion graphics": r"motion graphics", "ENG camera": r"eng camera", "control room": r"control room",
    "press conferences": r"press conferences", "broadcast": r"broadcast", "Photoshop": r"photoshop",
    "Illustrator": r"illustrator", "CapCut": r"capcut", "photography": r"photography",
    "technical support": r"technical support", "helpdesk": r"helpdesk", "Windows": r"\bwindows\b",
    "Linux": r"\blinux\b", "TCP/IP": r"tcp/ip", "Java": r"\bjava\b", "SQL": r"\bsql\b", "HTML/CSS": r"html/css",
    "SEO": r"\bseo\b", "generative AI": r"generative ai", "skills": r"\bskills\b",
    "teamwork": r"teamwork", "problem solving": r"problem solving", "available immediately": r"available immediately",
}


def check_en():
    L = ["## 6. CV en inglés (variante Audiovisual)", "",
         "| PDF | Páginas | Título | 7 secciones en inglés | Orden | Contacto | Raros | Prohibidos | Restos en español |",
         "|---|---|---|---|---|---|---|---|---|"]
    res = {}
    for suf in ("_EN", "_ConFoto_EN"):
        name = f"{BASE}_Audiovisual{suf}.pdf"
        r = check_pdf(CV / name, SECCIONES_EN)
        r["restos"] = [w for w in RESTOS_ES if w in r["text"]]
        res[suf] = r
        L.append(f"| {name} | {r['pages']} | {r['title']} | {'✅' if r['secciones_presentes'] else '❌'} | "
                 f"{'✅' if r['orden_ok'] else '❌'} | {'✅' if not r['faltan'] else '❌ ' + ', '.join(r['faltan'])} | "
                 f"{'✅' if not r['raros'] else '❌'} | {'✅ ninguno' if not r['prohibidos'] else '❌ ' + ', '.join(r['prohibidos'])} | "
                 f"{'✅ ninguno' if not r['restos'] else '⚠ ' + ', '.join(r['restos'])} |")
    d = Document(CV / f"{BASE}_Audiovisual_EN.docx")
    h1 = [p.text for p in d.paragraphs if p.style.name == "Heading 1"]
    L += ["", f"DOCX en inglés: Heading 1 {'✅' if h1 == SECCIONES_EN else '❌'} ({', '.join(h1)})", "",
          "| Palabra clave (inglés) | ¿Aparece? |", "|---|---|"]
    txt = res["_EN"]["text"]
    ok = 0
    for k, rx in KW_EN.items():
        hit = re.search(rx, txt) is not None
        ok += hit
        L.append(f"| {k} | {'✅ sí' if hit else '❌ no'} |")
    L += [f"| **Total** | **{ok}/{len(KW_EN)}** |", ""]
    for suf, r in res.items():
        print("EN" + suf, r["pages"], "pág |", "orden OK" if r["orden_ok"] else "ORDEN MAL", "| faltan:", r["faltan"],
              "| prohibidos:", r["prohibidos"], "| restos ES:", r["restos"])
    print("DOCX EN headings OK:", h1 == SECCIONES_EN, "| keywords EN:", f"{ok}/{len(KW_EN)}")
    return L


if __name__ == "__main__":
    main()
