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
| CV_Jesus_Mora_Perez_de_Leon_Audiovisual.docx | CV Jesús Mora Pérez de León – Audiovisual | Jesús Mora Pérez de León | ✅ 7 (Perfil profesional, Experiencia, Formación, Competencias técnicas, Proyectos, Idiomas, Información adicional) | 10 | ✅ ninguno |
| CV_Jesus_Mora_Perez_de_Leon_IT.docx | CV Jesús Mora Pérez de León – Soporte técnico IT | Jesús Mora Pérez de León | ✅ 7 (Perfil profesional, Experiencia, Formación, Competencias técnicas, Proyectos, Idiomas, Información adicional) | 10 | ✅ ninguno |

## 3. Palabras clave

⏸ = término marcado `[CONFIRMAR]`. No sale en el CV hasta que lo confirmes en `tools/cv_data.py`.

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
| **Total** | **29/29** | **29/29** |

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
| TCP/IP [CONFIRMAR] | ⏸ pendiente | ⏸ pendiente |
| copias de seguridad | ✅ sí | ✅ sí |
| Java | ✅ sí | ✅ sí |
| SQL | ✅ sí | ✅ sí |
| bases de datos | ✅ sí | ✅ sí |
| desarrollo de aplicaciones multiplataforma | ✅ sí | ✅ sí |
| Git [CONFIRMAR] | ⏸ pendiente | ⏸ pendiente |
| HTML/CSS [CONFIRMAR] | ⏸ pendiente | ⏸ pendiente |
| SEO | ✅ sí | ✅ sí |
| Google Search Console [CONFIRMAR] | ⏸ pendiente | ⏸ pendiente |
| Claude Code | ✅ sí | ✅ sí |
| Gemini | ✅ sí | ✅ sí |
| IA generativa | ✅ sí | ✅ sí |
| **Total** | **24/28** | **24/28** |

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

- 184 caracteres (máx. 220): ✅
- 179 caracteres (máx. 220): ✅

## 5. Pendiente `[CONFIRMAR]`

- `premiere_tv`
- `smr_incidencias`
- `smr_so`
- `tcpip`
- `html_css`
- `git`
- `search_console`
