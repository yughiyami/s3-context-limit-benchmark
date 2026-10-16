# Plan de la Fase 1 en la nube (Colab y Kaggle)

**Objetivo de la Fase 1:** adaptar el modelo base en español (Oído, Conformer-CTC Small de 13M parámetros) al canal telefónico, y medir cuánto mejora el error de palabras en audio telefónico sin empeorar en audio limpio.

**Criterio de avance (protocolo §9):** el error de palabras en la condición telefónica baja frente al modelo sin adaptar, y en la condición limpia sube como máximo 1 punto.

---

## 1. Decisiones de diseño

1. **Se simula el canal telefónico sin cambiar la frecuencia de muestreo del modelo.** El audio se baja a 8 kHz, pasa por un códec telefónico y vuelve a 16 kHz. El modelo y el firmware quedan iguales: las bandas por encima de 4 kHz simplemente llegan vacías. Esto aísla el efecto del canal. El front-end nativo a 8 kHz, con menos bandas, se compara en la Fase 3.
2. **Entrenamiento con anchos de banda mezclados:** 70% de los ejemplos con canal telefónico y 30% de banda ancha. Así el modelo no olvida el audio limpio (Yu et al.: el entrenamiento mixto recupera la banda angosta sin perder la ancha).
3. **Punto de partida: el `oido_es.tnm` publicado.** Oído no publica el checkpoint en punto flotante del español, solo el int8. Como su int8 queda a 0.1 punto del fp32, se reconstruye el modelo en PyTorch des-cuantizando el `.tnm`. Ver la tarea T1.
4. **Se usa su entrenador `train_nemo_stream.py` sin modificaciones de fondo.** Ya se puede reanudar (guarda modelo, promedio exponencial, optimizador y paso en `ckpt.pt`), entrena tanto en modo streaming como en modo frase completa, y usa la normalización fija que exige el firmware.
5. **Solo datos con licencias abiertas y sin "compartir igual":** Common Voice (CC0), VoxPopuli (CC0), Multilingual LibriSpeech (CC-BY-4.0) y FLEURS (CC-BY-4.0). Así el modelo resultante puede publicarse como CC-BY.

## 2. Cómo se evita depender de la conexión

| Riesgo | Mitigación |
|---|---|
| Colab corta por inactividad (~90 min) o por tiempo (~12 h) | **Colab solo para desarrollo y pruebas cortas.** El entrenamiento largo corre en Kaggle |
| Una sesión de Kaggle termina (~12 h) | Se corre como **"Save Version → Save & Run All (commit)"**: ejecuta el notebook completo **en segundo plano, sin el navegador abierto** |
| Se pierde el progreso al cortarse | **Checkpoint cada 30 minutos** a un repositorio privado de Hugging Face Hub, más uno al recibir la señal de terminación. Cada sesión **reanuda sola** desde el último checkpoint |
| Colab y Kaggle no comparten disco | **Almacenamiento neutral: Hugging Face Hub (privado).** Ahí viven los datos ya procesados y los checkpoints, así que cualquier plataforma puede retomar donde quedó la otra |
| Se agota la cuota semanal de Kaggle | El mismo notebook corre en Colab (o en Colab Pro si hace falta) sin cambios, retomando desde Hugging Face Hub |
| Una corrida falla a mitad de camino | Todos los pasos son **idempotentes**: si un archivo de datos ya existe, no se rehace; si hay checkpoint, se reanuda |

**Qué tiene que hacer el usuario una sola vez:**
1. Cuenta de Kaggle **verificada con teléfono**, requisito para usar GPU.
2. Cuenta de Hugging Face con un **token de escritura**, cargado como *secreto* en Kaggle (Add-ons → Secrets) y en Colab (panel de secretos), con el nombre `HF_TOKEN`. **El token nunca se escribe en el código ni en el chat.**
3. Un repositorio privado de Hugging Face para el proyecto, por ejemplo `<usuario>/s3-asr-f1`.

## 3. Tareas, dónde corre cada una y criterio de terminado

| # | Tarea | Dónde | Duración estimada | Terminada cuando |
|---|---|---|---|---|
| **T1** | Importador `.tnm` → PyTorch: leer el formato TNM1 de `export_nemo.py` al revés y armar el `state_dict` de `NemoSmall` | Local (CPU) | 1 día | Al re-exportar, el `.tnm` da **el mismo error de palabras** que el original en los subconjuntos de la Fase 0 (±0.1) |
| **T2** | Datos de entrenamiento: subconjunto de **~150 h** (MLS ~70 h, Common Voice ~50 h, VoxPopuli ~20 h, FLEURS train ~10 h), con su versión telefónica precalculada | **Kaggle en CPU** (no consume cuota de GPU) | 1–2 sesiones | Fragmentos FLAC y manifiestos en el repositorio privado de Hugging Face, con la configuración de códec de cada audio registrada |
| **T3** | Corrida piloto de 1 h: medir velocidad (pasos por hora), memoria y tamaño de lote | Kaggle GPU | 1 h | Presupuesto de pasos calculado; checkpoint y reanudación probados (cortando la sesión a propósito) |
| **T4** | Ajuste fino: 70% telefónico y 30% banda ancha, tasa de aprendizaje baja con decaimiento coseno, de 6.000 a 10.000 pasos (se ajusta con T3) | Kaggle GPU, en segundo plano | ~2–4 sesiones de 12 h | La pérdida de validación se estabiliza; queda el mejor checkpoint en Hugging Face Hub |
| **T5** | Evaluación: exportar a `.tnm`, error de palabras en la computadora (condiciones limpia y telefónica) y factor de tiempo real en el S3 | Local + placa | 1 día | Tabla de la Fase 1 con intervalos de confianza; criterio de avance evaluado |

**Presupuesto estimado:** de 25 a 50 h de GPU, es decir, entre 1 y 2 semanas de cuota de Kaggle. Se confirma con el piloto T3.

## 4. Simulación del canal telefónico

Para cada audio (con semilla fija, registrada en el manifiesto):
1. Bajar a 8 kHz y aplicar un filtro de banda telefónica de 300 a 3400 Hz.
2. Aplicar un códec elegido al azar: G.711 ley µ, G.711 ley A, AMR de banda angosta (4.75 a 12.2 kilobits por segundo), GSM de tasa completa u Opus de banda angosta (6 a 12 kilobits por segundo). Las herramientas son `ffmpeg` y `sox`, disponibles en Kaggle y en Colab.
3. Con cierta probabilidad, agregar ruido de fondo y reverberación (su `augment.py`).
4. Volver a 16 kHz.

**Prueba telefónica:** los mismos subconjuntos de MLS y FLEURS de la Fase 0, pasados por la cadena telefónica con **una semilla distinta**, más un códec reservado que **no se usa en el entrenamiento** (por ejemplo Opus a 8 kilobits por segundo), para medir si la adaptación generaliza.

## 5. Mediciones de la Fase 1

| Condición | Modelo base (Fase 0) | Modelo adaptado (Fase 1) |
|---|---|---|
| MLS y FLEURS, audio limpio | 10.61% / 11.33% (medido) | debe subir como máximo 1 punto |
| MLS y FLEURS, canal telefónico | por medir | debe bajar |
| MLS y FLEURS, códec reservado | por medir | debe bajar |
| Factor de tiempo real en el S3 | 2.061 | sin cambio esperado (misma arquitectura) |

## 6. Estructura de archivos que se va a crear

```
f1/
  dequant_tnm.py        T1: .tnm -> state_dict de NemoSmall
  make_telephone.py     T2: cadena telefónica reproducible (8 kHz, códec, ruido)
  build_subset.py       T2: selección de ~150 h y subida a Hugging Face Hub
  hub_ckpt.py           checkpoint y reanudación a través de Hugging Face Hub
  kaggle_train.ipynb    T3/T4: notebook para commit en segundo plano
  colab_train.ipynb     el mismo flujo para Colab (desarrollo y respaldo)
  eval_f1.sh            T5: error de palabras en la computadora, condiciones limpia y telefónica
results/f1/             tablas, configuración y registros
```

## 7. Riesgos propios de la Fase 1

| Riesgo | Mitigación |
|---|---|
| El importador `.tnm` → PyTorch no reproduce el modelo exacto | Validarlo con la tarea T1 antes de entrenar. Si falla, pedirle el checkpoint fp32 a los autores (Lokutor) |
| La cuota de Kaggle es menor que la esperada | Bajar a ~80 h de datos y unos 5.000 pasos; Colab como respaldo |
| Ajustar solo con canal telefónico degrada el audio limpio | Mezcla 70/30 y criterio de avance que limita la pérdida en limpio a ≤ 1 punto |
| El canal simulado no representa llamadas reales | Se valida con el nivel C (grabaciones humanas, opcionalmente por una llamada real) |
