"""Generates docs/protocolo-diagrama.excalidraw (open it at https://excalidraw.com).

Spanish text without abbreviations, as requested for the thesis committee.
Run: python docs/make_protocol_diagram.py
"""

import json
import random
import textwrap
from pathlib import Path

OUT = Path(__file__).with_name("protocolo-diagrama.excalidraw")
FONT = 2  # Helvetica-like "Normal" font: more readable than the hand-drawn one
LINE = 1.25
random.seed(7)
elements = []

COLORS = {
    "what": "#ffec99", "flow": "#a5d8ff", "chip": "#b2f2bb", "pc": "#e9ecef", "tech": "#d0bfff",
    "test": "#ffc9c9", "measure": "#ffd8a8", "levelA": "#c3fae8", "levelB": "#fff3bf",
    "levelC": "#fcc2d7", "phase": "#dbe4ff", "reuse": "#e6fcf5", "section": "transparent",
}


def _base(kind, x, y, w, h, **extra):
    el = {
        "id": f"{kind}-{len(elements)}-{random.randint(0, 1 << 30)}", "type": kind, "x": x, "y": y,
        "width": w, "height": h, "angle": 0, "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
        "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid", "roughness": 0, "opacity": 100,
        "groupIds": [], "frameId": None, "roundness": None, "seed": random.randint(1, 1 << 30),
        "version": 1, "versionNonce": random.randint(1, 1 << 30), "isDeleted": False,
        "boundElements": [], "updated": 1, "link": None, "locked": False,
    }
    el.update(extra)
    elements.append(el)
    return el


def wrap(text, chars):
    out = []
    for para in text.split("\n"):
        out += textwrap.wrap(para, chars) or [""]
    return out


def text(x, y, content, size=16, color="#1e1e1e", width_chars=None, align="left", container=None, w=None):
    lines = wrap(content, width_chars) if width_chars else content.split("\n")
    body = "\n".join(lines)
    width = w or max(len(l) for l in lines) * size * 0.55
    height = len(lines) * size * LINE
    return _base("text", x, y, width, height, text=body, originalText=body, fontSize=size, fontFamily=FONT,
                 textAlign=align, verticalAlign="middle" if container else "top", containerId=container,
                 lineHeight=LINE, autoResize=True, strokeColor=color)


def box(x, y, w, content, bg="transparent", size=16, bold_title=None, min_h=0, dashed=False):
    """Rectangle with wrapped text inside. Returns (element, height)."""
    chars = max(10, int((w - 24) / (size * 0.55)))
    lines = []
    if bold_title:
        lines += wrap(bold_title.upper(), chars) + [""]
    lines += wrap(content, chars)
    h = max(min_h, len(lines) * size * LINE + 24)
    rect = _base("rectangle", x, y, w, h, backgroundColor=bg, roundness={"type": 3},
                 strokeStyle="dashed" if dashed else "solid")
    t = text(x + 12, y + 12, "\n".join(lines), size=size, container=rect["id"], w=w - 24, align="center")
    t["height"] = h - 24
    rect["boundElements"] = [{"type": "text", "id": t["id"]}]
    return rect, h


def arrow(x1, y1, x2, y2, dashed=False, color="#1e1e1e"):
    return _base("arrow", x1, y1, x2 - x1, y2 - y1, points=[[0, 0], [x2 - x1, y2 - y1]],
                 lastCommittedPoint=None, startBinding=None, endBinding=None, startArrowhead=None,
                 endArrowhead="arrow", strokeStyle="dashed" if dashed else "solid", strokeColor=color,
                 roundness={"type": 2})


def section(x, y, w, h, title):
    _base("rectangle", x, y, w, h, strokeColor="#868e96", strokeStyle="dashed", strokeWidth=1)
    text(x + 20, y + 14, title, size=24, color="#343a40")


# ---------------------------------------------------------------- title
text(40, 20, "PROTOCOLO DE INVESTIGACIÓN", size=36)
text(40, 72, "Transcripción del habla en tiempo real dentro de un microcontrolador ESP32-S3 para detectar "
             "a tiempo el contexto de fraude en llamadas telefónicas en español", size=20, width_chars=120)

X0, W = 40, 2400

# ---------------------------------------------------------------- 1. qué se va a hacer
y = 150
section(X0, y, W, 330, "1. Qué se va a hacer")
box(X0 + 20, y + 60, 760,
    "Determinar qué combinación de extracción de características acústicas, modelo de reconocimiento "
    "automático del habla y precisión numérica permite transcribir español telefónico en tiempo real "
    "dentro del ESP32-S3, y cuánta capacidad de detectar fraude se conserva frente a un reconocedor sin "
    "restricciones de cómputo.", COLORS["what"], bold_title="Objetivo general", min_h=250)
hyp = [
    ("Hipótesis 1", "Un modelo de 4 a 7 millones de parámetros, en enteros de 8 bits, transcribe más rápido que el "
                    "tiempo real con menos de 25 por ciento de error de palabras en habla telefónica."),
    ("Hipótesis 2", "La normalización adaptativa de energía sobre el espectrograma Mel es la mejor extracción de "
                    "características; el canal telefónico pesa más que la extracción elegida."),
    ("Hipótesis 3", "Cuantizar durante el entrenamiento pierde como máximo 1 punto de error de palabras."),
    ("Hipótesis 4", "La detección de fraude se mantiene mientras el error de palabras sea menor a 30 por ciento."),
    ("Hipótesis 5", "El fraude se detecta como máximo un turno después de que aparece, con menos de 5 por ciento "
                    "de falsas alarmas en llamadas legítimas."),
    ("Hipótesis 6", "La voz sintética sobrestima el rendimiento: se mide la diferencia contra voz humana."),
]
hx = X0 + 800
for i, (t, c) in enumerate(hyp):
    box(hx + (i % 3) * 530, y + 60 + (i // 3) * 130, 510, c, COLORS["what"], size=15, bold_title=t, min_h=118)

# ---------------------------------------------------------------- 2. cómo funciona
y = 500
section(X0, y, W, 330, "2. Cómo funciona el sistema que se evalúa")
flow = [
    ("Llamada telefónica", "Audio de cada turno a 8 kilohercios, con códec telefónico simulado", COLORS["pc"]),
    ("Computadora", "Envía el audio al microcontrolador por cable USB, siempre el mismo para todas las pruebas",
     COLORS["pc"]),
    ("ESP32-S3: características acústicas", "Espectrograma Mel, coeficientes cepstrales en escala Mel o Mel con "
     "normalización adaptativa de energía", COLORS["chip"]),
    ("ESP32-S3: modelo de reconocimiento", "Red Conformer de vocabulario abierto que escribe fragmentos de "
     "palabras, en enteros de 8 o 4 bits", COLORS["chip"]),
    ("ESP32-S3: decodificador", "Búsqueda por haz con modelo de lenguaje y sesgo hacia palabras de fraude "
     "(clave, código, transferencia)", COLORS["chip"]),
    ("Computadora: detector de fraude", "Después de cada turno decide si hay fraude con todo lo dicho hasta "
     "ese momento; emite alerta y tiempo", COLORS["pc"]),
]
bw, gap = 360, 46
for i, (t, c, bg) in enumerate(flow):
    bx = X0 + 20 + i * (bw + gap)
    box(bx, y + 70, bw, c, bg, size=16, bold_title=t, min_h=190)
    if i < len(flow) - 1:
        arrow(bx + bw + 4, y + 165, bx + bw + gap - 4, y + 165)
text(X0 + 20, y + 280, "Verde: corre dentro del microcontrolador.   Gris: corre en la computadora "
     "(el detector puede pasar al microcontrolador en una fase opcional).", size=16, color="#495057")

# ---------------------------------------------------------------- 3. tecnologías
y = 850
section(X0, y, W, 420, "3. Tecnologías y cómo se usan")
tech = [
    ("ESP32-S3", "Microcontrolador de dos núcleos a 240 megahercios, 16 megabytes de memoria flash y 8 megabytes de "
     "memoria externa. Ejecuta las características, el modelo y el decodificador."),
    ("ESP-IDF", "Entorno de desarrollo de Espressif. Con él se programa el firmware de banco de pruebas en "
     "lenguaje C y C++."),
    ("ESP-DL y rutinas propias", "Motor de inferencia de redes neuronales de Espressif. Ejecuta el modelo "
     "cuantizado; donde no alcance se usan rutinas propias, como en el trabajo Oído."),
    ("esp-ppq", "Cuantizador de Espressif. Convierte el modelo entrenado a enteros de 8 o 16 bits y genera el "
     "archivo que se graba en la memoria flash."),
    ("PyTorch y NVIDIA NeMo", "Bibliotecas de aprendizaje profundo en la computadora. Sirven para ajustar el "
     "modelo preentrenado a 8 kilohercios, reducirlo y cuantizarlo durante el entrenamiento."),
    ("Cliente en Python", "Programa de la computadora que envía el audio por el puerto serie, recibe el texto y "
     "mide tiempos y memoria."),
    ("ElevenLabs", "Servicio de voz sintética con muchas voces y acentos del español. Genera las llamadas del "
     "nivel B, con voces de prueba distintas de las de entrenamiento."),
    ("Common Voice y Multilingual LibriSpeech", "Corpus públicos con miles de hablantes humanos en español. Se "
     "usan para entrenar y para medir el error de transcripción en el nivel A."),
    ("scikit-learn", "Biblioteca de aprendizaje automático. Implementa el detector de fraude por turnos y los "
     "intervalos de confianza por remuestreo."),
    ("Git y GitHub", "Control de versiones del código, los resultados y el protocolo, en un repositorio privado."),
]
tw = 455
for i, (t, c) in enumerate(tech):
    box(X0 + 20 + (i % 5) * (tw + 20), y + 65 + (i // 5) * 175, tw, c, COLORS["tech"], size=15,
        bold_title=t, min_h=160)

# ---------------------------------------------------------------- 4. qué se prueba / 5. cómo se mide
y = 1290
section(X0, y, 1180, 470, "4. Qué se va a probar (lo que se cambia)")
tests = [
    ("Tamaño del modelo", "13 millones de parámetros (línea base), 7 millones y 4 millones"),
    ("Extracción de características", "Espectrograma Mel, coeficientes cepstrales en escala Mel y Mel con "
     "normalización adaptativa de energía"),
    ("Precisión numérica", "Punto flotante de 32 bits, enteros de 8 bits después de entrenar, enteros de 8 bits "
     "durante el entrenamiento y enteros de 4 bits"),
    ("Modo de procesamiento", "Frase completa o en fragmentos continuos (transmisión en tiempo real)"),
    ("Canal", "Audio limpio de 16 kilohercios frente a audio telefónico de 8 kilohercios con códec"),
    ("Decodificación", "Directa, con modelo de lenguaje, o con sesgo hacia palabras de fraude"),
]
for i, (t, c) in enumerate(tests):
    box(X0 + 20 + (i % 2) * 575, y + 65 + (i // 2) * 130, 555, c, COLORS["test"], size=15, bold_title=t,
        min_h=118)

section(X0 + 1220, y, 1180, 470, "5. Cómo se mide (lo que se observa)")
measures = [
    ("Calidad de la transcripción", "Tasa de error de palabras y tasa de error de caracteres, con intervalos de "
     "confianza de 95 por ciento"),
    ("Velocidad", "Factor de tiempo real medido en la placa: si es menor a 1, transcribe más rápido de lo que "
     "se habla"),
    ("Latencia y memoria", "Tiempo hasta el texto final de cada turno; memoria interna, memoria externa y "
     "memoria flash usadas"),
    ("Detección de fraude", "Puntaje F1, precisión y exhaustividad por llamada, con intervalos de confianza"),
    ("Detección temprana", "Turnos y segundos desde la evidencia de fraude hasta la alerta"),
    ("Falsas alarmas", "Llamadas legítimas y llamadas legítimas difíciles marcadas como fraude, por separado"),
]
for i, (t, c) in enumerate(measures):
    box(X0 + 1240 + (i % 2) * 575, y + 65 + (i // 2) * 130, 555, c, COLORS["measure"], size=15,
        bold_title=t, min_h=118)

# ---------------------------------------------------------------- 6. niveles
y = 1780
section(X0, y, W, 420, "6. Niveles de evaluación: con qué voz se prueba cada cosa")
levels = [
    ("Nivel A: voz humana pública", COLORS["levelA"],
     "Qué es: la parte de prueba de Common Voice y Multilingual LibriSpeech en español, miles de hablantes "
     "reales, convertida a canal telefónico.\nPara qué: medir el error de transcripción con voces humanas y "
     "compararlo con la literatura.\nCuánto cuesta: no hay que grabar nada."),
    ("Nivel B: voz sintética de muchas voces", COLORS["levelB"],
     "Qué es: los 200 guiones de llamadas generados con ElevenLabs, de 10 a 20 voces de distintos acentos. "
     "Seis voces se reservan solo para la prueba.\nPara qué: medir la detección de fraude a gran escala "
     "(294 llamadas de prueba, 168 de fraude).\nCómo se reporta: siempre como condición sintética."),
    ("Nivel C: validación con personas", COLORS["levelC"],
     "Qué es: 4 personas (2 parejas) leen los 49 guiones de prueba, con consentimiento escrito.\nPara qué: "
     "comprobar que lo medido en el nivel B se sostiene con voz real (98 llamadas, 56 de fraude) y medir la "
     "diferencia entre voz sintética y humana.\nCuánto cuesta: unas 6 horas por pareja."),
]
for i, (t, bg, c) in enumerate(levels):
    box(X0 + 20 + i * 790, y + 65, 770, c, bg, size=16, bold_title=t, min_h=330)

# ---------------------------------------------------------------- 7. fases
y = 2220
section(X0, y, W, 470, "7. Fases y criterio para avanzar")
phases = [
    ("Fase 0: línea base", "Reproducir en el ESP32-S3 el reconocedor Conformer de 13 millones de parámetros en "
     "español (trabajo Oído). Avanza si el error coincide con lo publicado y se mide la velocidad real."),
    ("Fase 1: canal telefónico", "Ajustar el modelo a 8 kilohercios con códecs simulados. Avanza si mejora el "
     "error frente al modelo sin ajustar."),
    ("Fase 2: tamaño", "Reducir el modelo a 7 y 4 millones de parámetros. Avanza si al menos una versión "
     "transcribe más rápido que el tiempo real."),
    ("Fase 3: características", "Comparar las tres extracciones con el modelo fijo. Avanza con un ranking con "
     "intervalos de confianza."),
    ("Fase 4: precisión numérica", "Comparar 32 bits, 8 bits y 4 bits. Avanza con la pérdida por cuantizar "
     "medida."),
    ("Fase 5: fraude de punta a punta", "Detección de fraude con el reconocedor dentro del chip, en el nivel B "
     "y validada en el nivel C."),
]
pw, pgap = 360, 46
for i, (t, c) in enumerate(phases):
    px = X0 + 20 + i * (pw + pgap)
    box(px, y + 65, pw, c, COLORS["phase"], size=15, bold_title=t, min_h=240)
    if i < len(phases) - 1:
        arrow(px + pw + 4, y + 185, px + pw + pgap - 4, y + 185)
box(X0 + 20, y + 330, W - 40, "Desde ahora y al mismo tiempo que las fases 0 a 4: generar las voces sintéticas del "
    "nivel B y grabar a las 4 personas del nivel C. Las dos tareas son necesarias para la fase 5.",
    COLORS["levelB"], size=17, bold_title="En paralelo", min_h=110, dashed=True)

# ---------------------------------------------------------------- 8. reutilización
y = 2710
section(X0, y, W, 330, "8. Qué se reutiliza del trabajo hecho")
reuse = [
    ("Se mantiene", "Firmware del banco de pruebas y protocolo entre computadora y microcontrolador; extracción "
     "de características validada; cadena de cuantización y exportación; evaluador de fraude por turnos; "
     "los 200 guiones con su turno de fraude marcado."),
    ("Cambia de rol", "Los clasificadores de palabras aisladas medidos en el chip quedan como estudio preliminar "
     "y línea base económica. Las voces sintéticas actuales pasan a ser solo voces de entrenamiento."),
    ("Se descarta como evidencia", "Probar con las mismas dos voces sintéticas del entrenamiento y con los "
     "límites de cada palabra ya dados: no mide transcripción en tiempo real."),
]
for i, (t, c) in enumerate(reuse):
    box(X0 + 20 + i * 790, y + 65, 770, c, COLORS["reuse"], size=16, bold_title=t, min_h=240)

scene = {"type": "excalidraw", "version": 2, "source": "https://excalidraw.com", "elements": elements,
         "appState": {"viewBackgroundColor": "#ffffff", "gridSize": None}, "files": {}}
OUT.write_text(json.dumps(scene, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"wrote {OUT} with {len(elements)} elements")
