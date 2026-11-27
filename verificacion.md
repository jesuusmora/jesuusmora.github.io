# Verificación de los CV

Generado por `tools/verify.py`. El texto se extrae de los PDF con PyMuPDF, que equivale a `pdftotext`.

## 1. Extracción de texto de los PDF

| PDF | Páginas | Título (metadatos) | Autor | 7 secciones | Orden de lectura | Datos de contacto | Caracteres raros | Términos prohibidos |
|---|---|---|---|---|---|---|---|---|
| CV_Jesus_Mora_Perez_de_Leon_Audiovisual.pdf | 2 | CV Jesús Mora Pérez de León – Audiovisual | Jesús Mora Pérez de León | ✅ | ✅ | ✅ | ✅ ninguno | ✅ ninguno |
| CV_Jesus_Mora_Perez_de_Leon_Audiovisual_ConFoto.pdf | 2 | CV Jesús Mora Pérez de León – Audiovisual | Jesús Mora Pérez de León | ✅ | ✅ | ✅ | ✅ ninguno | ✅ ninguno |
| CV_Jesus_Mora_Perez_de_Leon_IT.pdf | 2 | CV Jesús Mora Pérez de León – Soporte técnico IT | Jesús Mora Pérez de León | ✅ | ✅ | ✅ | ✅ ninguno | ✅ ninguno |
| CV_Jesus_Mora_Perez_de_Leon_IT_ConFoto.pdf | 2 | CV Jesús Mora Pérez de León – Soporte técnico IT | Jesús Mora Pérez de León | ✅ | ✅ | ✅ | ✅ ninguno | ✅ ninguno |

Inicio del texto extraído (variante Audiovisual):

```
Jesús Mora Pérez de León Operador de Cámara y Editor de Vídeo · Técnico Superior en Realización y Producción Audiovisual Zalamea la Real (Huelva) · Disponibilidad para desplazarme a Huelva y Sevilla Teléfono: +34 663 251 309 · Email: jesuusmp@gmail.com Portfol
```

## 2. DOCX

| DOCX | Título | Autor | Heading 1 | Heading 2 | Prohibidos |
|---|---|---|---|---|---|
| CV_Jesus_Mora_Perez_de_Leon_Audiovisual.docx | CV Jesús Mora Pérez de León – Audiovisual | Jesús Mora Pérez de León | ✅ 7 (Perfil profesional, Experiencia, Formación, Competencias técnicas (Skills), Proyectos, Idiomas, Información adicional) | 10 | ✅ ninguno |
| CV_Jesus_Mora_Perez_de_Leon_IT.docx | CV Jesús Mora Pérez de León – Soporte técnico IT | Jesús Mora Pérez de León | ✅ 7 (Perfil profesional, Experiencia, Formación, Competencias técnicas (Skills), Proyectos, Idiomas, Información adicional) | 10 | ✅ ninguno |

## 3. Palabras clave

⏸ = descartado a propósito (Git: "poco o nada"). Todo lo demás de [CONFIRMAR] está confirmado y aparece.

### Lista A · Audiovisual

| Palabra clave | Audiovisual | IT |
|---|---|---|
| operador de cámara | ✅ sí | ✅ sí |
| cámara ENG | ✅ sí | ✅ sí |
| grabación en plató y exteriores | ✅ sí | ✅ sí |
| edición de vídeo | ✅ sí | ✅ sí |
| montaje de vídeo | ✅ sí | ✅ sí |
| postproducción | ✅ sí | ✅ sí |
| Adobe Premiere Pro | ✅ sí | ✅ sí |
| Adobe After Effects | ✅ sí | ✅ sí |
| DaVinci Resolve | ✅ sí | ✅ sí |
| Final Cut Pro (añadida) | ✅ sí | ✅ sí |
| etalonaje / corrección de color | ✅ sí | ✅ sí |
| motion graphics | ✅ sí | ✅ sí |
| Adobe Photoshop | ✅ sí | ✅ sí |
| Adobe Illustrator | ✅ sí | ✅ sí |
| Adobe Creative Cloud | ✅ sí | ✅ sí |
| CapCut | ✅ sí | ✅ sí |
| realización | ✅ sí | ✅ sí |
| control de realización | ✅ sí | ✅ sí |
| informativos | ✅ sí | ✅ sí |
| ruedas de prensa | ✅ sí | ✅ sí |
| microfonía | ✅ sí | ✅ sí |
| captación de sonido | ✅ sí | ✅ sí |
| producción audiovisual | ✅ sí | ✅ sí |
| contenido para redes sociales | ✅ sí | ✅ sí |
| Reels | ✅ sí | ✅ sí |
| TikTok | ✅ sí | ✅ sí |
| YouTube | ✅ sí | ✅ sí |
| fotografía | ✅ sí | ✅ sí |
| retoque fotográfico | ✅ sí | ✅ sí |
| IA generativa | ✅ sí | ✅ sí |
| **Total** | **30/30** | **30/30** |

### Lista B · IT / soporte técnico

| Palabra clave | Audiovisual | IT |
|---|---|---|
| soporte técnico | ✅ sí | ✅ sí |
| soporte a usuarios | ✅ sí | ✅ sí |
| helpdesk | ✅ sí | ✅ sí |
| resolución de incidencias | ✅ sí | ✅ sí |
| diagnóstico hardware y software | ✅ sí | ✅ sí |
| montaje y reparación de equipos | ✅ sí | ✅ sí |
| mantenimiento preventivo y correctivo | ✅ sí | ✅ sí |
| Windows | ✅ sí | ✅ sí |
| Linux | ✅ sí | ✅ sí |
| instalación de sistemas operativos | ✅ sí | ✅ sí |
| redes LAN | ✅ sí | ✅ sí |
| cableado | ✅ sí | ✅ sí |
| routers | ✅ sí | ✅ sí |
| switches | ✅ sí | ✅ sí |
| Wi-Fi | ✅ sí | ✅ sí |
| TCP/IP | ✅ sí | ✅ sí |
| copias de seguridad | ✅ sí | ✅ sí |
| Java | ✅ sí | ✅ sí |
| SQL | ✅ sí | ✅ sí |
| bases de datos | ✅ sí | ✅ sí |
| desarrollo de aplicaciones multiplataforma | ✅ sí | ✅ sí |
| Git (descartado: poco o nada) | ⏸ descartado | ⏸ descartado |
| HTML/CSS | ✅ sí | ✅ sí |
| SEO | ✅ sí | ✅ sí |
| Google Search Console | ✅ sí | ✅ sí |
| Claude Code | ✅ sí | ✅ sí |
| Gemini | ✅ sí | ✅ sí |
| IA generativa | ✅ sí | ✅ sí |
| **Total** | **27/28** | **27/28** |

### Comunes

| Palabra clave | Audiovisual | IT |
|---|---|---|
| trabajo en equipo | ✅ sí | ✅ sí |
| resolución de problemas | ✅ sí | ✅ sí |
| capacidad de aprendizaje | ✅ sí | ✅ sí |
| creatividad | ✅ sí | ✅ sí |
| disponibilidad inmediata | ✅ sí | ✅ sí |
| **Total** | **5/5** | **5/5** |

## 4. Titulares de LinkedIn

- 194 caracteres (máx. 220): ✅
- 179 caracteres (máx. 220): ✅

## 5. Términos en `False` en CONFIRMAR (no aparecen)

- `git`

## 6. CV en inglés (variante Audiovisual)

| PDF | Páginas | Título | 7 secciones en inglés | Orden | Contacto | Raros | Prohibidos | Restos en español |
|---|---|---|---|---|---|---|---|---|
| CV_Jesus_Mora_Perez_de_Leon_Audiovisual_EN.pdf | 2 | CV Jesús Mora Pérez de León – Audiovisual (English) | ✅ | ✅ | ✅ | ✅ | ✅ ninguno | ✅ ninguno |
| CV_Jesus_Mora_Perez_de_Leon_Audiovisual_ConFoto_EN.pdf | 2 | CV Jesús Mora Pérez de León – Audiovisual (English) | ✅ | ✅ | ✅ | ✅ | ✅ ninguno | ✅ ninguno |

DOCX en inglés: Heading 1 ✅ (Professional Summary, Experience, Education, Technical Skills, Projects, Languages, Additional Information)

| Palabra clave (inglés) | ¿Aparece? |
|---|---|
| camera operator | ✅ sí |
| video editing | ✅ sí |
| Adobe Premiere Pro | ✅ sí |
| DaVinci Resolve | ✅ sí |
| Final Cut Pro | ✅ sí |
| After Effects | ✅ sí |
| post-production | ✅ sí |
| color grading | ✅ sí |
| motion graphics | ✅ sí |
| ENG camera | ✅ sí |
| control room | ✅ sí |
| press conferences | ✅ sí |
| broadcast | ✅ sí |
| Photoshop | ✅ sí |
| Illustrator | ✅ sí |
| CapCut | ✅ sí |
| photography | ✅ sí |
| technical support | ✅ sí |
| helpdesk | ✅ sí |
| Windows | ✅ sí |
| Linux | ✅ sí |
| TCP/IP | ✅ sí |
| Java | ✅ sí |
| SQL | ✅ sí |
| HTML/CSS | ✅ sí |
| SEO | ✅ sí |
| generative AI | ✅ sí |
| skills | ✅ sí |
| teamwork | ✅ sí |
| problem solving | ✅ sí |
| available immediately | ✅ sí |
| **Total** | **31/31** |
