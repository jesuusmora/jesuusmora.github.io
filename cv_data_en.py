"""English version of the CV (Audiovisual variant).

Faithful translation of tools/cv_data.py (variant A). Same facts, nothing added.
If you change something in cv_data.py, change it here too.
"""
from cv_data import (NOMBRE, EMAIL, TELEFONO, TELEFONO_HREF, WEB_PORTFOLIO, DRIVE,  # noqa: F401
                     PIXELSBERRY, LINKEDIN)

ETIQUETAS = {
    "lang": "en", "lang_docx": "en-GB", "sufijo": "_EN", "slug_sufijo": "-en",
    "secciones": ["Professional Summary", "Experience", "Education", "Technical Skills",
                  "Projects", "Languages", "Additional Information"],
    "enlace": "Link", "foto_alt": "Photo of", "variante": "VERSION",
    "texto_plano": "cv-plain-text-en.txt",
}

VARIANTES = {
    "A": {
        "slug": "audiovisual",
        "nombre_archivo": "Audiovisual",
        "titulo": "Audiovisual (English)",
        "titular": "Camera Operator & Video Editor · Advanced Vocational Diplomas in Audiovisual Directing and Production",
        "perfil": (
            "Camera operator and video editor with two Advanced Vocational Diplomas (Spain), in Audiovisual "
            "Directing and in Audiovisual Production, and hands-on experience at three TV stations: Canal Luz TV, "
            "Teleonuba and PTV Sevilla. I shoot in the studio and on location, cover news and press conferences, "
            "and handle the whole process: camera, microphones, control room and editing in Adobe Premiere Pro, "
            "DaVinci Resolve or Final Cut Pro, until the piece is ready to broadcast or publish. Versatile profile: "
            "I also have a background in IT systems and networks, I am studying Multiplatform App Development and "
            "I work with generative AI."
        ),
        "orden_competencias": ["edicion", "camara", "diseno", "ia", "sistemas", "desarrollo"],
    },
}


def experiencia(variante):
    return [
        {
            "cargo": "Camera and Editing Technician (Internship, TV Directing)",
            "empresa": "Canal Luz TV", "ciudad": "Palos de la Frontera (Huelva, Spain)",
            "fechas": "2024-2025 academic year (4 months)",
            "vinetas": [
                "Operated studio and field cameras at press conferences and official events held by local town councils.",
                "Shot news stories and edited them in Final Cut Pro for broadcast on the channel.",
                "Assisted in the control room during studio recordings and broadcasts.",
                "Set up guest microphones and prepared the studio technically.",
            ],
        },
        {
            "cargo": "Camera and Editing Technician (Internship, TV Directing)",
            "empresa": "Teleonuba", "ciudad": "Huelva (Spain)",
            "fechas": "2023-2024 academic year (2 months)",
            "vinetas": [
                "Operated studio cameras and covered press conferences and municipal events.",
                "Shot news stories and edited the videos in DaVinci Resolve for broadcast.",
                "Assisted in the control room.",
                "Set up guest microphones in the studio.",
            ],
        },
        {
            "cargo": "Audiovisual Production and Camera Technician (Internship, TV Production)",
            "empresa": "PTV Sevilla", "ciudad": "Seville (Spain)",
            "fechas": "2022-2023 academic year (4 months)",
            "vinetas": [
                "Covered press conferences and official events held by local town councils.",
                "Shot news as a camera operator and edited the pieces broadcast by the channel in Adobe Premiere Pro.",
                "Recorded in the studio, set up guest microphones and supported the control room.",
            ],
        },
        {
            "cargo": "IT Support Technician (Internship, Computer Systems and Networks)",
            "empresa": "IES Nuevo Milenio (secondary school)", "ciudad": "Zalamea la Real (Huelva, Spain)",
            "fechas": "2020-2021 academic year (4 months)",
            "vinetas": [
                "Carried out maintenance of the school's computers.",
                "Provided technical support to the school's users.",
                "Helped manage the school network.",
            ],
        },
    ]


FORMACION = [
    {"titulo": "Advanced Vocational Diploma in Multiplatform Application Development (DAM), in progress",
     "centro": "MEDAC", "ciudad": "Seville", "fechas": "2026 – Present"},
    {"titulo": "Advanced Vocational Diploma in Audiovisual and Live Show Directing (Técnico Superior en Realización)",
     "centro": "IES Pablo Neruda", "ciudad": "Huelva", "fechas": "2023 – 2025"},
    {"titulo": "Advanced Vocational Diploma in Audiovisual and Live Show Production (Técnico Superior en Producción)",
     "centro": "IES Néstor Almendros", "ciudad": "Tomares (Seville)", "fechas": "2021 – 2023"},
    {"titulo": "Intermediate Vocational Diploma in Computer Systems and Networks (SMR)",
     "centro": "IES Diego Angulo", "ciudad": "Valverde del Camino (Huelva)", "fechas": "2019 – 2021"},
]


def competencias():
    return {
        "edicion": ("Editing and post-production",
                    "Adobe Premiere Pro (advanced), DaVinci Resolve (editing, color grading and color correction), "
                    "Final Cut Pro, video editing, post-production, Adobe After Effects (animation, visual effects "
                    "and motion graphics), CapCut (social media content: Reels, TikTok and YouTube)"),
        "camara": ("Camera and directing",
                   "Camera operation, ENG camera, studio and location shooting, news, press conferences and official "
                   "events, control room assistance, microphones and sound recording, audiovisual planning and "
                   "production, photography"),
        "diseno": ("Design",
                   "Adobe Photoshop (photo retouching), Adobe Illustrator (graphic design), Adobe Creative Cloud"),
        "sistemas": ("Systems and networks",
                     "Technical support, user support and helpdesk, hardware and software troubleshooting, incident "
                     "resolution, computer and peripheral assembly and repair, preventive and corrective maintenance, "
                     "Windows and Linux installation, LAN networks (cabling, routers, switches and Wi-Fi), TCP/IP, backups"),
        "desarrollo": ("Development (in training)",
                       "Java, SQL and databases, multiplatform application development (DAM), HTML/CSS"),
        "ia": ("AI and digital tools",
               "Generative AI (Claude Code, Gemini, Google Flow), SEO and Google ranking, Google Search Console, "
               "domain and hosting management, office software (documents, spreadsheets and presentations)"),
    }


PROYECTOS = [
    {"titulo": "pixelsberry.com: free online tools website", "tipo": "Personal project", "fechas": "Present",
     "url": PIXELSBERRY,
     "vinetas": [
         "Built and launched a website of free online tools for PC users and video and photo content creators.",
         "I run the whole project: design, domain, hosting, Google ranking (SEO) and social media promotion.",
     ]},
    {"titulo": "Own video production and generative AI", "tipo": "Personal project", "fechas": "Present",
     "url": DRIVE,
     "vinetas": [
         "I create and edit my own videos with Adobe Premiere Pro and generative AI tools such as Google Flow.",
     ]},
]

IDIOMAS = ["Spanish: native", "English: basic (A2), currently preparing for B2"]

ADICIONAL = [
    "Available immediately, compatible with my studies (classes only on Thursdays, 12:00–20:00).",
    "Driving licence (category B). Willing to travel to Huelva and Seville.",
    "Soft skills: teamwork, problem solving, ability to learn and creativity.",
]


def contacto():
    lineas = [
        ["Zalamea la Real (Huelva, Spain) · Willing to travel to Huelva and Seville"],
        ["Phone: ", (TELEFONO_HREF, TELEFONO), " · Email: ", (f"mailto:{EMAIL}", EMAIL)],
        ["Portfolio: ", (WEB_PORTFOLIO, WEB_PORTFOLIO)],
        ["Video portfolio: ", (DRIVE, DRIVE)],
        ["Personal website: ", (PIXELSBERRY, PIXELSBERRY)],
    ]
    if LINKEDIN:
        lineas.append(["LinkedIn: ", (LINKEDIN, LINKEDIN)])
    return lineas
