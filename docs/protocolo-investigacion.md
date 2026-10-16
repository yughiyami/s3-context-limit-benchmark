# Protocolo de investigación

**Título provisional:** Transcripción del habla en tiempo real sobre un microcontrolador ESP32-S3 para la detección temprana de contexto de fraude en llamadas telefónicas en español: comparación de front-ends acústicos y modelos ASR bajo restricciones de cómputo.

**Versión:** 1.1 (2026-10-16). Reemplaza el diseño de clasificación de palabras aisladas (ver §11).
Cambio respecto de la 1.0: la evaluación pasa a tener tres niveles de datos (A: corpus humanos públicos, B: TTS multivoz, C: validación humana reducida). Ver §7.

---

## 1. Problema

Detectar una llamada fraudulenta en tiempo real exige saber qué se está diciendo. En el proyecto previo (`detectar_llamadas`), el ESP32 clásico solo capturaba el audio y la transcripción se hacía fuera del dispositivo. Hacerla dentro de un microcontrolador barato tiene tres ventajas: privacidad (el audio no sale del equipo), costo y funcionamiento sin conexión.

La creencia de partida era que un microcontrolador solo puede manejar unas 300 palabras. Ese tope corresponde a reconocedores de **vocabulario cerrado**, como ESP-SR MultiNet, que acepta como máximo 300 comandos, solo en inglés y chino. Los modelos de **vocabulario abierto** con unidades de subpalabra (CTC con BPE) no tienen ese tope, y ya existe una prueba de concepto en el mismo chip: Oído (arXiv 2610.13447) corre un Conformer-CTC de ~13M parámetros en un ESP32-S3 N16R8, pero todavía a 1.97 veces el tiempo real en un núcleo.

**Hueco que cubre esta tesis.** No hay ningún estudio que compare front-ends acústicos y tamaños de modelo ASR en un microcontrolador, para español telefónico (8 kHz), cuantizados, y medidos en función de su efecto sobre la detección de fraude. Tampoco existe una curva que relacione la calidad del ASR (WER) con la detección de fraude.

## 2. Objetivos

**Objetivo general.** Determinar qué combinación de front-end acústico, modelo ASR y cuantización permite transcribir español telefónico en tiempo real dentro de un ESP32-S3, y cuánta capacidad de detectar contexto de fraude se conserva respecto de un ASR de referencia sin restricciones.

**Objetivos específicos.**
- **OE1.** Reproducir en el ESP32-S3 disponible una línea base de ASR de vocabulario abierto en español (Conformer-CTC Small) y medir su WER, RTF, latencia y memoria.
- **OE2.** Adaptar la línea base al canal telefónico: 8 kHz y simulación de códecs.
- **OE3.** Reducir el tamaño del encoder hasta lograr RTF < 1 en el chip, y cuantificar cuánta precisión cuesta.
- **OE4.** Comparar front-ends (log-mel, MFCC y log-mel con PCEN) con el modelo fijo, en float y cuantizado.
- **OE5.** Comparar esquemas de cuantización: fp32, int8 PTQ, int8 QAT e int4.
- **OE6.** Medir de punta a punta la detección de fraude (F1 y tiempo hasta la alerta) sobre llamadas sintéticas multivoz (nivel B), validarla con llamadas recreadas por hablantes humanos (nivel C), y construir la curva WER → F1 de detección.
- **OE7.** Cuantificar la brecha entre evaluar con voz sintética y con voz humana, tanto en WER como en F1 de fraude.

## 3. Preguntas de investigación e hipótesis

| # | Pregunta | Hipótesis (falsable) |
|---|---|---|
| **PI1** | ¿Puede un ESP32-S3 transcribir español telefónico de vocabulario abierto en tiempo real? | **H1:** un encoder CTC de 4–7M parámetros en int8 logra RTF < 1 en un núcleo, con WER ≤ 25% en habla telefónica recreada. |
| **PI2** | ¿Qué front-end conviene bajo cuantización y a 8 kHz? | **H2:** log-mel con PCEN iguala o supera a log-mel y a MFCC en WER, y es el que menos se degrada en int8. Las diferencias entre front-ends son menores que el efecto del canal (8 kHz con códec). |
| **PI3** | ¿Cuánto se pierde al cuantizar? | **H3:** int8 QAT queda a ≤ 1 punto de WER del fp32; int8 PTQ y int4 se degradan más. |
| **PI4** | ¿Qué calidad de ASR necesita la detección de fraude? | **H4:** el F1 de fraude se mantiene dentro de 0.05 del techo (texto perfecto) mientras el WER ≤ 30%, y cae rápido por encima. |
| **PI5** | ¿Qué tan temprano se detecta el fraude con ASR en el chip? | **H5:** la mediana del tiempo hasta la alerta está a ≤ 1 turno de la evidencia (`risk_turn`), con ≤ 5% de falsas alarmas en llamadas legítimas. |
| **PI6** | ¿Cuánto sobrestima la voz sintética el rendimiento real? | **H6:** con el mismo ASR y el mismo detector, el WER sobre voz sintética multivoz (B) es menor que sobre voz humana (C), y el F1 de fraude en B supera al de C. La brecha se reporta con IC. |

## 4. Premisas y alcance

**Premisas (lo que se da por sentado):**
1. **Hardware fijo:** ESP32-S3 (QFN56, rev 0.2), 16 MB de flash, 8 MB de PSRAM octal, 240 MHz y dos núcleos LX7. El mismo módulo que usa Oído (N16R8). Sin acelerador neuronal.
2. **Motor de inferencia:** ESP-DL (int8/int16) o kernels propios. El modelo se entrena en PC y se despliega en el chip.
3. **Entrada:** audio telefónico mono a 8 kHz. En los experimentos se inyecta desde la PC por USB o UART, para que todas las condiciones reciban exactamente el mismo audio. El micrófono queda fuera de alcance.
4. **Tiempo real** significa RTF < 1 medido en la placa, con procesamiento en streaming por chunks.
5. **El fraude se define por actos observables**: pedido de credenciales, códigos, dinero o acceso remoto, bajo presión o suplantación, según el esquema de etiquetas de `semantic_fraud` y `risk_turn`.
6. **Los datos de entrenamiento de ASR son públicos y abiertos**: Common Voice es (CC0), MLS es (CC BY 4.0), VoxPopuli es y FLEURS. El español telefónico licenciado por LDC (Fisher, CALLHOME) no se usa.
7. **La voz sintética no reemplaza a la humana como evidencia.** El WER del ASR se mide con voz humana real de corpus públicos (nivel A). La detección de fraude se mide a escala con TTS multivoz (nivel B), siempre reportada como condición sintética, y se valida con un subconjunto grabado por personas (nivel C). Ninguna conclusión sobre fraude se apoya solo en el nivel B.
8. **Hablantes y voces disjuntos**: ninguna voz sintética de prueba ni ningún hablante humano de prueba aparece en entrenamiento o ajuste. Ningún guion de prueba se usa para entrenar el detector ni para ajustar el ASR.

**Dentro del alcance:** ASR en el chip, front-end en el chip, cuantización, streaming, detector de fraude (en la PC en la fase principal; en el chip como objetivo opcional) y métricas en la placa.

**Fuera del alcance:** captura con micrófono real, cancelación de eco, separación de interlocutores (cada turno se procesa por separado), integración con la app Android, entrenar modelos grandes desde cero y LLMs.

## 5. Diseño experimental

**Variables independientes (lo que se varía):**

| Factor | Niveles |
|---|---|
| Tamaño del encoder | ~13M (línea base), ~7M, ~4M |
| Front-end | log-mel (23–40 bandas a 8 kHz), MFCC-13, log-mel con PCEN |
| Cuantización | fp32 (PC), int8 PTQ, int8 QAT, int4 (solo pesos) |
| Streaming | enunciado completo, o chunks (p. ej. 32 frames) |
| Canal | 16 kHz limpio (control), 8 kHz con códec |
| Decodificación | greedy CTC, beam con LM, o beam con sesgo hacia términos de fraude |

**Variables dependientes (lo que se mide):** WER y CER; recall de términos de fraude; RTF, latencia, RAM, PSRAM y flash; F1, precisión y recall de detección; tiempo hasta la alerta; falsas alarmas en llamadas legítimas y en negativos difíciles.

**Variables controladas:** el mismo audio de prueba, el mismo detector, la misma normalización de texto, la misma semilla y la misma placa en todas las condiciones.

**Diseño factorial fraccionado.** No se cruzan todos los niveles: el factorial completo tendría unas 300 celdas. Cada fase fija lo que ganó la anterior: canal → tamaño → front-end → cuantización → decodificación. Esto se declara como limitación.

## 6. Arquitectura del sistema evaluado

```
Llamada (8 kHz, por turno) ──USB──► ESP32-S3
    front-end (log-mel | MFCC | PCEN)        ← en el chip
    encoder CTC (Conformer/Zipformer, int8)  ← en el chip
    decodificador CTC (+ LM / sesgo)         ← en el chip
    texto parcial por chunk ──USB──► PC
PC: detector de fraude por prefijo de turno → alerta + tiempo
```

El detector corre en la PC durante la fase principal. Pasarlo al chip (OE opcional) solo tiene sentido si cabe en el tiempo que deja libre el ASR.

## 7. Datos: tres niveles de evaluación

La evaluación se reparte en tres niveles, para que cada afirmación del paper descanse en el tipo de voz que le corresponde y la grabación humana quede en un tamaño factible.

| Nivel | Fuente | Qué mide | Cómo se reporta |
|---|---|---|---|
| **A. Voz humana pública** | Particiones de test de Common Voice es y MLS es (miles de hablantes), convertidas a 8 kHz con códec | **WER/CER del ASR** con voces humanas reales; comparación con la literatura (Oído, Whisper tiny) | Resultado principal de ASR |
| **B. TTS multivoz** | Los 200 guiones sintetizados con **10–20 voces** de varios acentos del español (por ejemplo ElevenLabs), más las 2 voces OneCore actuales | **Detección de fraude a escala**: F1, tiempo hasta la alerta, falsas alarmas, curva WER → F1 | **Siempre rotulado como condición sintética** |
| **C. Validación humana** | **4 hablantes** (2 parejas) leen los **49 guiones de prueba** | Comprueba que lo medido en B se sostiene con voz real: WER en el dominio y F1 de fraude | Resultado de validación, con IC; brecha B−C (PI6) |

**Entrenamiento (nunca se evalúa con estos datos):**
- **ASR:** Common Voice es, MLS es, VoxPopuli es y FLEURS es, remuestreados a 8 kHz, con códecs (G.711, AMR-NB, GSM, Opus de baja tasa), ruido y speed perturbation.
- **Aumento de dominio:** los 151 guiones de entrenamiento y las 814 frases, sintetizados con las voces de entrenamiento del nivel B.
- **Detector de fraude:** transcripciones de los 151 guiones de entrenamiento.

**Reglas del nivel B (TTS multivoz).**
- **Voces disjuntas:** por ejemplo, 14 voces para entrenar y 6 voces distintas solo para la prueba, con acentos y géneros equilibrados en ambos grupos.
- La prueba usa solo los 49 guiones de prueba (`corpus/text/dialogue_split.json`).
- Cada voz sintética se registra en un manifiesto (proveedor, ID de voz, acento, género, configuración y fecha), para que la síntesis sea reproducible.
- **No se clonan voces de personas reales.** Solo se usan voces de catálogo o diseñadas sintéticamente.
- El texto de los guiones se envía a un servicio externo. Son guiones inventados y no contienen datos personales; esto se declara en el paper. Se respetan los términos de uso del proveedor.
- La conversión a canal telefónico es la misma de A y C: 8 kHz con códec.

**Protocolo de grabación del nivel C.**
- **4 hablantes nativos** (2 parejas), con variedad de género y acento. **Ninguno participa en el entrenamiento** ni presta su voz para otra cosa del proyecto.
- Cada pareja lee los **49 guiones de prueba** (28 de fraude, 15 legítimos y 6 negativos difíciles), y cada persona hace los dos roles en sesiones distintas. Resultado: **98 llamadas, 56 de fraude**.
- **Un WAV por turno a 16 kHz**, en una habitación silenciosa y con el teléfono a distancia normal. Después se aplica la misma conversión telefónica. Opcional: un subconjunto grabado a través de una llamada real entre dos teléfonos.
- Lectura natural; se regraba si se salta una palabra. Las desviaciones se anotan en `rec/<hablante>/session.txt`.
- **Consentimiento informado por escrito** para usar la voz con fines de investigación.
- Una segunda persona revisa las etiquetas `risk_turn` y `label` de los 49 guiones de prueba, y se reporta el acuerdo entre anotadores (kappa de Cohen).
- Duración estimada: ~6 h de grabación por pareja, en dos o tres sesiones.

**Tamaño de muestra.** Con 56 llamadas de fraude humanas y un recall cercano a 0.9, el IC de Wilson del 95% mide aproximadamente ±0.08. Alcanza para validar o refutar el nivel B, pero no para comparar finamente entre modelos. Esas comparaciones finas se hacen en B (6 voces de prueba × 49 guiones = 294 llamadas, 168 de fraude), y en C se verifica que el orden de los modelos se mantenga.

## 8. Métricas y análisis estadístico

- **ASR:** WER y CER con normalización explícita (minúsculas, sin puntuación, tildes conservadas, números en palabras). IC del 95% por bootstrap por bloques de hablante.
- **En la placa:** RTF (mediana y p95), latencia del texto final después de que termina el turno, pico de RAM interna, PSRAM y flash.
- **Fraude:** F1, precisión y recall con IC de Wilson o bootstrap por llamada; tiempo hasta la alerta (en turnos y segundos); recall a los 30, 60 y 120 s; F-latency (eRisk); tasa de falsas alarmas separando legítimas y negativos difíciles.
- **Curva WER → F1:** con el texto de referencia, las salidas de cada modelo y cuantización, y errores sintéticos inyectados entre 5% y 40% de WER.
- **Por nivel:** todas las métricas se reportan por separado para A, B y C. Nunca se mezclan niveles en un mismo número.
- **Comparaciones pareadas** entre condiciones: bootstrap pareado sobre las mismas llamadas, o McNemar para decisiones por llamada.

## 9. Fases y criterios de avance

| Fase | Qué se hace | Criterio para pasar a la siguiente |
|---|---|---|
| **F0. Línea base** | Reproducir Oído (o un Conformer-CTC Small es equivalente) en el S3: compilar, correr y medir RTF/WER en CV/MLS es | WER es dentro de ±2 puntos de lo publicado; RTF medido en la placa |
| **F1. Canal** | Ajuste fino a 8 kHz con códecs; medir en 16 kHz y 8 kHz | WER a 8 kHz con códec documentado; mejora frente a no adaptar |
| **F2. Tamaño** | Destilar o reducir el encoder (~7M y ~4M); medir RTF y WER | Al menos una variante con RTF < 1 en el chip |
| **F3. Front-end** | log-mel vs MFCC vs PCEN con el modelo de F2 fijo, en float e int8 | Ranking con IC; diferencias significativas o declaradas como empate |
| **F4. Cuantización** | fp32 / int8 PTQ / int8 QAT / int4 sobre el ganador | Pérdida por cuantización cuantificada |
| **F5. Fraude de punta a punta** | Nivel B (TTS multivoz) → ASR en el chip → detector; curva WER → F1; detección temprana. Validación con el nivel C (humano) | Resultados con IC en B (≥ 150 llamadas de fraude) y en C (56); brecha B−C reportada |
| F6 (opcional) | Detector y sesgo de decodificación dentro del chip | RTF total < 1 |

**Orden de dependencia:** F0 → F1 → F2 → F3 → F4. **En paralelo desde ya:** síntesis multivoz del nivel B (horas) y grabación del nivel C (4 hablantes, unas 12 h en total). Las dos son necesarias para F5.

## 10. Reutilización del trabajo hecho

| Componente existente | Cómo se reutiliza | Qué cambia |
|---|---|---|
| Firmware ESP-IDF (`firmware/`): protocolo PC↔S3, buffer en PSRAM, dos enlaces UART y USB, medición de tiempos y memoria | **Se mantiene como banco de pruebas** | Nuevo tipo de ASR, `ASR_CTC`; entrada por chunks en streaming; respuesta con texto parcial |
| Front-ends en C validados (log-mel, MFCC) y su referencia en NumPy y PyTorch | **Se mantienen**; son los niveles de la variable front-end | Parámetros a 8 kHz (FFT de 256, 23–40 bandas); se agrega PCEN |
| Exportación esp-ppq → ESP-DL (ecualización, int8/int16, empaquetado leyendo la cabecera PDL3) | **Se mantiene** para los modelos que soporte ESP-DL | Conformer: verificar cada operador o usar kernels propios (como Oído) |
| Cliente host `s3bench` y evaluador en el dispositivo (reintentos, caché, reanudación) | **Se mantienen** | Métricas WER y RTF por chunk |
| Corpus: 200 guiones, `risk_turn`, división 151/49, 814 frases | **Los 151 guiones de entrenamiento alimentan el entrenamiento (B); los 49 de prueba son el material de B y de la grabación C** | Revisión de etiquetas por una segunda persona; división por guion y por voz o hablante |
| Pipeline TTS (`corpus/synthesize*.py`, manifiestos, conversión a WAV de 16 kHz) | **Base para la síntesis multivoz del nivel B** | Agregar un proveedor multivoz (por ejemplo ElevenLabs) y el manifiesto de voces |
| TTS OneCore (30k audios, 2.2 GB) con marcas de tiempo por palabra | **Aumento de datos y pruebas de humo**; sus 2 voces pasan a ser voces de entrenamiento de B | Deja de usarse como prueba |
| Detector de diálogos en línea (`dialogue_eval.py`: prefijos, IC bootstrap, retraso, falsas alarmas) | **Se mantiene** como evaluador de fraude | Entrada: texto ASR; se agregan F-latency, recall@t y la curva WER → F1 |
| Clasificadores DS-CNN / TC-ResNet8 / BC-ResNet (35 modelos medidos) | **Se reportan como estudio preliminar** y como línea base KWS (combinación #4) | Re-evaluación en streaming con VAD y voz humana, solo con unas decenas de términos de fraude |
| Lecciones técnicas (ver HANDOFF) | Se aplican | — |

## 11. Qué se descarta y por qué

El diseño anterior —clasificar palabras aisladas de 100 a 4055 clases, con los límites de cada palabra dados por el TTS y la prueba con las mismas 2 voces— **no mide transcripción en tiempo real**. Tiene tres problemas:
1. La segmentación oráculo no existe en una llamada.
2. Un clasificador cerrado no escala ni maneja palabras fuera de vocabulario.
3. Usar las mismas voces en entrenamiento y prueba infla los resultados.

Sus resultados, por ejemplo TC-ResNet8 + MFCC con 87.3% a 4055 palabras en el chip, **no se presentan como capacidad de transcripción**. Se presentan como estudio preliminar del costo de inferencia en el chip y de la robustez a int8 de cada arquitectura y front-end, que sigue siendo información válida.

## 12. Riesgos y mitigaciones

| Riesgo | Mitigación |
|---|---|
| Oído es un preprint sin revisión; su código es GPLv3 | Reproducir antes de usarlo como línea base. Si el firmware deriva de su código, publicarlo bajo GPLv3 o reimplementarlo |
| Una GTX 1650 de 4 GB no alcanza para entrenar Conformer con 2500 h | Partir de checkpoints preentrenados (Oído es, CC-BY; NeMo es), ajuste fino y destilación. GPU en la nube (Colab o Kaggle) para F1 y F2 |
| ESP-DL no soporta todos los operadores de Conformer | Usar los kernels del proyecto Oído, o pasar a una arquitectura solo convolucional (estilo QuartzNet o Citrinet) |
| No conseguir los 4 hablantes del nivel C | Arrancar ya. Con 2 hablantes (1 pareja) sigue habiendo 49 llamadas humanas; se declara un IC más ancho |
| Términos de uso, costo o cambios del proveedor de TTS | Los 200 guiones suman ~123k caracteres por voz: la prueba (49 guiones × 6 voces) son ~180k caracteres; el entrenamiento con 14 voces sobre los 151 guiones son ~1.3M. Si el presupuesto no alcanza, se usa el proveedor comercial **solo para las voces de prueba**, y TTS abiertos multivoz locales para entrenar. Guardar los WAV generados y el manifiesto de voces |
| El nivel B sobrestima el rendimiento | Es la hipótesis H6: se mide la brecha con C y se reporta; ninguna conclusión de fraude se apoya solo en B |
| WER telefónico alto (> 30%) | Es un resultado en sí mismo, y la curva WER → F1 dice si alcanza para detectar fraude |
| Modo de dos núcleos incorrecto en Oído | Reportar solo mediciones de un núcleo; tratar el doble núcleo como trabajo propio y verificado |

## 13. Entregables

1. Firmware de banco de pruebas con ASR CTC en streaming en el ESP32-S3.
2. Recetas de entrenamiento, adaptación a 8 kHz y cuantización, reproducibles.
3. Corpus de llamadas de fraude recreadas en español: guiones con etiquetas revisadas, versión sintética multivoz (B) y versión leída por personas (C). Hoy no existe ninguno público.
4. Tablas de resultados con IC: WER, RTF, memoria y F1 de fraude para cada condición.
5. Curva WER → F1 de detección de fraude.
6. Paper: método, resultados y limitaciones.

## 14. Limitaciones que se declaran desde ya

- Llamadas recreadas: sintéticas (B) o leídas por personas (C), no llamadas fraudulentas reales.
- La validación humana (C) es chica (4 hablantes, 98 llamadas): confirma tendencias, pero no permite comparaciones finas entre modelos.
- Interlocutores procesados por turno, sin separación automática.
- Diseño factorial fraccionado, no completo.
- El detector de fraude corre en la PC en la fase principal.
- Las etiquetas de fraude provienen de guiones redactados (con asistencia) y se validan con una segunda persona.
