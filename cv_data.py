"""Fuente única de datos del CV (aprobada en cv/cv-maestro.md).

CONFIRMAR: términos que NO aparecen en el CV original. Mientras estén en False
no salen en ningún archivo generado. Ponlos en True solo si los dominas de verdad.
"""

CONFIRMAR = {
    # Respuestas de Jesús (26/11/2026). Editor por televisión: PTV Sevilla -> Premiere Pro,
    # Teleonuba -> DaVinci Resolve, Canal Luz TV -> Final Cut Pro (va directo en las viñetas).
    "smr_incidencias": True,    # Prácticas SMR: resolvió incidencias hw/sw
    "smr_so": True,             # Prácticas SMR: instaló Windows y Linux
    "tcpip": True,              # TCP/IP (visto en el ciclo de SMR)
    "html_css": True,           # HTML/CSS
    "git": False,               # "Poco o nada" -> no se pone
    "search_console": True,     # Google Search Console (pixelsberry)
}

NOMBRE = "Jesús Mora Pérez de León"
EMAIL = "jesuusmp@gmail.com"
TELEFONO = "+34 663 251 309"
TELEFONO_HREF = "tel:+34663251309"
UBICACION = "Zalamea la Real (Huelva)"
MOVILIDAD = "Disponibilidad para desplazarme a Huelva y Sevilla"
WEB_PORTFOLIO = "https://jesuusmora.github.io/"
DRIVE = "https://drive.google.com/drive/folders/1DiKKjuTyknWEhI9XYWcHuupyHsGeM-8U"
PIXELSBERRY = "https://pixelsberry.com/"
LINKEDIN = "https://www.linkedin.com/in/jesus-mora-5a4742163/"

VARIANTES = {
    "A": {
        "slug": "audiovisual",
        "nombre_archivo": "Audiovisual",
        "titulo": "Audiovisual",
        "titular": "Operador de Cámara y Editor de Vídeo · Técnico Superior en Realización y Producción Audiovisual",
        "perfil": (
            "Operador de cámara y editor de vídeo con doble titulación de Técnico Superior en Realización "
            "y en Producción de Proyectos Audiovisuales y Espectáculos, y experiencia práctica en tres "
            "televisiones: Canal Luz TV, Teleonuba y PTV Sevilla. Grabo en plató y en exteriores, cubro "
            "informativos y ruedas de prensa, y me encargo de todo el proceso: cámara, microfonía, control "
            "de realización y montaje en Adobe Premiere Pro, DaVinci Resolve o Final Cut Pro, hasta dejar la pieza lista para emitir o "
            "publicar. Perfil versátil: también tengo base en sistemas y redes, estudio DAM y trabajo con IA generativa."
        ),
        "orden_competencias": ["edicion", "camara", "diseno", "ia", "sistemas", "desarrollo"],
    },
    "IT": {
        "slug": "it",
        "nombre_archivo": "IT",
        "titulo": "Soporte técnico IT",
        "titular": "Técnico de Soporte Informático y Sistemas · Técnico en Sistemas Microinformáticos y Redes · Estudiante de DAM",
        "perfil": (
            "Técnico de soporte informático y sistemas, Técnico en Sistemas Microinformáticos y Redes (SMR) "
            "y estudiante del Técnico Superior en Desarrollo de Aplicaciones Multiplataforma (DAM). "
            "Tengo experiencia práctica en mantenimiento de equipos, soporte técnico a usuarios y gestión de la "
            "red de un centro educativo. Monto, configuro y reparo equipos, diagnostico incidencias de "
            "hardware y software, y trabajo con Windows, Linux, redes LAN y copias de seguridad. Tengo base en Java "
            "y SQL, y he creado y gestiono de principio a fin mi propia web, pixelsberry.com."
        ),
        "orden_competencias": ["sistemas", "desarrollo", "ia", "edicion", "camara", "diseno"],
    },
}


def c(key, text):
    """Devuelve el texto solo si el término está confirmado."""
    return text if CONFIRMAR[key] else ""


def experiencia(variante):
    exp = [
        {
            "cargo": "Técnico de Cámara y Edición (Prácticas FCT de Realización)",
            "empresa": "Canal Luz TV", "ciudad": "Palos de la Frontera (Huelva)",
            "fechas": "Curso 2024-2025 (4 meses)",
            "tags": ["Cámara en plató", "Exteriores / ENG", "Control de realización", "Microfonía", "Final Cut Pro"],
            "vinetas": [
                "Operé la cámara en plató y en exteriores en ruedas de prensa y convocatorias institucionales de los ayuntamientos de la zona.",
                "Grabé noticias y monté y edité las piezas con Final Cut Pro para su emisión en la cadena.",
                "Asistí en el control de realización durante grabaciones y emisiones en plató.",
                "Coloqué la microfonía de los invitados y preparé técnicamente el plató.",
            ],
        },
        {
            "cargo": "Técnico de Cámara y Edición (Prácticas FCT de Realización)",
            "empresa": "Teleonuba", "ciudad": "Huelva",
            "fechas": "Curso 2023-2024 (2 meses)",
            "tags": ["Cámara en plató", "Ruedas de prensa", "Control de realización", "Microfonía", "DaVinci Resolve"],
            "vinetas": [
                "Operé la cámara en plató y cubrí ruedas de prensa y actos municipales.",
                "Grabé noticias y monté y edité los vídeos con DaVinci Resolve para su emisión.",
                "Asistí en el control de realización.",
                "Coloqué la microfonía de los invitados en plató.",
            ],
        },
        {
            "cargo": "Técnico Audiovisual de Producción y Cámara (Prácticas FCT de Producción)",
            "empresa": "PTV Sevilla", "ciudad": "Sevilla",
            "fechas": "Curso 2022-2023 (4 meses)",
            "tags": ["Producción", "Operador de cámara", "Informativos", "Microfonía", "Premiere Pro"],
            "vinetas": [
                "Cubrí ruedas de prensa y convocatorias de los ayuntamientos de la zona.",
                "Grabé noticias como operador de cámara y monté y edité con Adobe Premiere Pro las piezas que emitió la cadena.",
                "Grabé en plató, coloqué la microfonía de los invitados y apoyé en el control de realización.",
            ],
        },
        {
            "cargo": "Técnico de Soporte Informático (Prácticas FCT de SMR)",
            "empresa": "IES Nuevo Milenio", "ciudad": "Zalamea la Real (Huelva)",
            "fechas": "Curso 2020-2021 (4 meses)",
            "tags": ["Soporte a usuarios", "Mantenimiento de equipos", "Redes", "Hardware"],
            "vinetas": [
                "Realicé el mantenimiento de los equipos informáticos del centro.",
                "Di soporte técnico a los usuarios del centro.",
                "Colaboré en la gestión de la red del centro.",
            ]
            + ([c("smr_incidencias", "Diagnostiqué y resolví incidencias de hardware y software.")] if variante == "IT" else [])
            + ([c("smr_so", "Instalé y configuré sistemas operativos Windows y Linux.")] if variante == "IT" else []),
        },
    ]
    for e in exp:
        e["vinetas"] = [v for v in e["vinetas"] if v]
    return exp


FORMACION = [
    {"titulo": "Técnico Superior en Desarrollo de Aplicaciones Multiplataforma (DAM), en curso",
     "centro": "MEDAC", "ciudad": "Sevilla", "fechas": "2026 – Actualidad",
     "nota": "Java, bases de datos SQL y desarrollo de aplicaciones."},
    {"titulo": "Técnico Superior en Realización de Proyectos Audiovisuales y Espectáculos",
     "centro": "IES Pablo Neruda", "ciudad": "Huelva", "fechas": "2023 – 2025",
     "nota": "Realización en plató y exteriores, control de realización, montaje y postproducción."},
    {"titulo": "Técnico Superior en Producción de Audiovisuales y Espectáculos",
     "centro": "IES Néstor Almendros", "ciudad": "Tomares (Sevilla)", "fechas": "2021 – 2023",
     "nota": "Planificación y producción de proyectos audiovisuales."},
    {"titulo": "Técnico en Sistemas Microinformáticos y Redes (Grado Medio)",
     "centro": "IES Diego Angulo", "ciudad": "Valverde del Camino (Huelva)", "fechas": "2019 – 2021",
     "nota": "Montaje y reparación de equipos, sistemas operativos y redes locales."},
]


def competencias():
    tcp = c("tcpip", ", TCP/IP")
    web = ", ".join(x for x in [c("html_css", "HTML/CSS"), c("git", "Git")] if x)
    gsc = c("search_console", ", Google Search Console")
    return {
        "edicion": ("Edición y postproducción",
                    "Adobe Premiere Pro (nivel avanzado), DaVinci Resolve (edición, etalonaje y corrección de color), "
                    "Final Cut Pro, montaje de vídeo, edición de vídeo, postproducción, "
                    "Adobe After Effects (animación, efectos visuales y motion graphics), "
                    "CapCut (contenido para redes sociales: Reels, TikTok y YouTube)"),
        "camara": ("Cámara y realización",
                   "Operador de cámara, cámara ENG, grabación en plató y exteriores, informativos, ruedas de prensa "
                   "y actos institucionales, apoyo en el control de realización, microfonía y captación de sonido, "
                   "planificación y producción audiovisual, fotografía"),
        "diseno": ("Diseño",
                   "Adobe Photoshop (retoque fotográfico), Adobe Illustrator (diseño gráfico), Adobe Creative Cloud"),
        "sistemas": ("Sistemas y redes",
                     "Soporte técnico, soporte a usuarios y helpdesk, diagnóstico de hardware y software, resolución "
                     "de incidencias, montaje y reparación de equipos y periféricos, mantenimiento preventivo y "
                     f"correctivo, instalación de sistemas operativos Windows y Linux, redes LAN (cableado, routers, "
                     f"switches y Wi-Fi){tcp}, copias de seguridad"),
        "desarrollo": ("Desarrollo (en formación)",
                       "Java, SQL y bases de datos, desarrollo de aplicaciones multiplataforma (DAM)"
                       + (f", {web}" if web else "")),
        "ia": ("IA y herramientas digitales",
               f"IA generativa (Claude Code, Gemini, Google Flow), SEO y posicionamiento en Google{gsc}, "
               "gestión de dominio y hosting, ofimática (documentos, hojas de cálculo y presentaciones)"),
    }


PROYECTOS = [
    {"titulo": "pixelsberry.com: web de herramientas online gratuitas", "tipo": "Proyecto personal", "fechas": "Actualidad",
     "url": PIXELSBERRY,
     "vinetas": [
         "Creé y publiqué una web de herramientas online gratuitas para usuarios de PC y creadores de contenido de vídeo y fotografía.",
         "Gestiono todo el proyecto: diseño, dominio, alojamiento (hosting), posicionamiento en Google (SEO) y promoción en redes sociales.",
     ]},
    {"titulo": "Producción de vídeo propia e IA generativa", "tipo": "Proyecto personal", "fechas": "Actualidad",
     "url": DRIVE,
     "vinetas": [
         "Creo y monto vídeos por cuenta propia con Adobe Premiere Pro y herramientas de IA generativa como Google Flow.",
     ]},
]

IDIOMAS = ["Español: nativo", "Inglés: básico (A2), preparando el B2"]

ADICIONAL = [
    "Disponibilidad inmediata, compatible con mis estudios (solo tengo clase los jueves de 12:00 a 20:00 h).",
    "Carnet de conducir B. Disponibilidad para desplazarme a Huelva y Sevilla.",
    "Soft skills (competencias personales): trabajo en equipo, resolución de problemas, capacidad de aprendizaje y creatividad.",
]


def contacto():
    """Lista de líneas; cada línea es una lista de segmentos (texto | (url, etiqueta))."""
    lineas = [
        [f"{UBICACION} · {MOVILIDAD}"],
        ["Teléfono: ", (TELEFONO_HREF, TELEFONO), " · Email: ", (f"mailto:{EMAIL}", EMAIL)],
        ["Portfolio web: ", (WEB_PORTFOLIO, WEB_PORTFOLIO)],
        ["Portfolio de vídeo: ", (DRIVE, DRIVE)],
        ["Web personal: ", (PIXELSBERRY, PIXELSBERRY)],
    ]
    if LINKEDIN:
        lineas.append(["LinkedIn: ", (LINKEDIN, LINKEDIN)])
    return lineas


# Etiquetas del documento (las usa build_cv.py)
ETIQUETAS = {
    "lang": "es", "lang_docx": "es-ES", "sufijo": "", "slug_sufijo": "",
    "secciones": ["Perfil profesional", "Experiencia", "Formación", "Competencias técnicas (Skills)",
                  "Proyectos", "Idiomas", "Información adicional"],
    "enlace": "Enlace", "foto_alt": "Foto de", "variante": "VARIANTE",
    "texto_plano": "cv-texto-plano.txt",
}
