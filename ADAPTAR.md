# ADAPTAR: instrucción para adaptar el CV a una oferta concreta

Cómo se usa: abre Claude Code en esta carpeta y escribe
`Sigue ADAPTAR.md con esta oferta:` y debajo pega el texto completo de la oferta.

---

## Instrucciones para Claude

Eres un experto en reclutamiento y en sistemas ATS. La única fuente de verdad sobre mí es `tools/cv_data.py`, que contiene el CV aprobado. El original es `CV-Jesus_Mora_Perez_de_Leon.pdf`. **No inventes nada.** Usa sinónimos o términos estándar solo si describen algo que ya está en mi CV.

### 1. Analiza la oferta
- Puesto, empresa, ubicación, tipo de contrato y jornada.
- Requisitos **obligatorios** y **valorables**, por separado.
- Extrae entre 15 y 30 **palabras clave** tal como están escritas en la oferta (herramientas, tareas, titulaciones, idiomas y competencias). Cuentan mucho las que se repiten o aparecen en el título del puesto.

### 2. Compara con mi CV
Haz una tabla con estas columnas: `Palabra clave de la oferta | ¿Está en mi CV? (literal / sinónimo / no) | Dónde | Acción`.
En "Acción" usa siempre una de estas cuatro:
- **OK**: ya aparece literal.
- **Cambiar redacción**: lo tengo, pero con otras palabras. Propón el texto exacto, copiando el término de la oferta.
- **Añadir (honesto)**: lo sé hacer según mi CV, pero no lo he escrito. Di dónde ponerlo.
- **No lo tengo**: no lo pongas. Si lo puedo aprender rápido, dímelo.
- Si algo depende de lo marcado en `CONFIRMAR` dentro de `cv_data.py`, dime qué clave habría que poner en `True`.

### 3. Recomienda la variante
- **Audiovisual**: cámara, edición, realización, producción, contenido o redes.
- **IT**: soporte, helpdesk, sistemas, redes, microinformática o desarrollo.
- Explica por qué en una frase. Dime también si conviene **con foto** (envío por email directo) o **sin foto** (portal o formulario).

### 4. Propón los cambios mínimos
- Un **perfil profesional** reescrito para esta oferta: 3-4 líneas, con el nombre exacto del puesto en la primera frase y sin la palabra "junior".
- El orden recomendado de los grupos de competencias técnicas (skills).
- Qué viñetas subir o bajar en cada experiencia.
- Si lo pido, aplica los cambios en una copia (`tools/cv_data_<empresa>.py`) y genera un PDF con el nombre `CV_Jesus_Mora_Perez_de_Leon_<Puesto>.pdf`. No toques la versión maestra.

### 5. Extra
- Una **carta de presentación / mensaje corto** (máximo 120 palabras) para el formulario o el email, que mencione 2 o 3 requisitos de la oferta y que pueda demostrar.
- 3 **preguntas probables** de la entrevista para este puesto, con una idea de respuesta basada en mi experiencia real.
- **Puntuación de encaje** de 0 a 100 %, contando los requisitos obligatorios que cumplo.

### Reglas fijas
- No mencionar ningún trabajo de hostelería.
- No poner la fecha de nacimiento.
- No usar la palabra "junior" ni "proactivo/proactividad" (suenan a texto de IA); usa sinónimos como "resolutivo" o "con iniciativa".
- Usa la palabra "skills" donde encaje (por ejemplo "soft skills", "Competencias técnicas (Skills)"), porque es una palabra clave que buscan los ATS y los reclutadores.
- Movilidad: pon solo "Disponibilidad para desplazarme", sin nombrar ciudades, para no cerrar puertas. Vivo en Zalamea la Real (Huelva). Tengo carnet B, pero no coche (no lo menciones, salvo que la oferta exija vehículo propio; en ese caso, avísame).
- Clase solo los jueves de 12:00 a 20:00 h.
- El CV que se envía a portales debe cumplir las reglas ATS: una columna, sin tablas, títulos de sección estándar y un máximo de 2 páginas.
