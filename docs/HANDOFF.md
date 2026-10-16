# Handoff para la próxima sesión

Leer primero: `docs/protocolo-investigacion.md` (qué y cómo). Este archivo dice **dónde está todo y cómo operarlo**.

## Estado al 2026-10-16

- El objetivo se reformuló: **ASR en streaming en el ESP32-S3** para detectar fraude, no clasificación de palabras. Ver el protocolo, §11.
- **Fase F0 completada (2026-10-16), ver `results/f0/README.md`:** el error de palabras de Oído en español se reproduce a ±0.1 puntos (MLS 10.61%, FLEURS 11.33% con modelo de lenguaje) y el factor de tiempo real en nuestro S3 da 2.061× (publicado 2.06×).
- **Próximo paso: fase F1**, adaptar el modelo al canal telefónico. Plan detallado en `docs/plan-f1-nube.md`: Kaggle para entrenar en segundo plano, Colab para desarrollo, checkpoints en un repositorio privado de Hugging Face Hub y reanudación automática. **T1 completada** (`results/f1/T1.md`): modelo reconstruido en PyTorch, re-exportación idéntica byte por byte. Siguiente: T2 (datos telefónicos en Kaggle CPU), que necesita las cuentas de Kaggle y Hugging Face del usuario.
- **Estado de la placa:** el S3 tiene grabado el firmware de Oído. Para volver al banco de pruebas propio: `bash scripts/idf.sh -p COM9 -b 921600 flash` y regrabar un paquete de modelos.
- **Oído:** clonado en `D:/proyectos/proyecto/third_party/oido` (GPLv3, fuera de este repo). Firmware compilado con ESP-IDF 5.5.1 (`~/esp/esp-idf-v5.5.1`). La evaluación en la computadora corre en WSL Debian con `~/oido-venv`.
- **En paralelo** (protocolo v1.1, §7, tres niveles):
  - **Nivel B:** sintetizar los guiones con 10–20 voces multiacento (por ejemplo ElevenLabs), con voces de prueba disjuntas de las de entrenamiento y un manifiesto de voces. El pipeline base está en `corpus/synthesize_dialogues.py`.
  - **Nivel C:** 4 hablantes (2 parejas) leen los 49 guiones de prueba (`corpus/text/dialogue_split.json`), con consentimiento escrito.
  - **Nivel A:** no requiere grabar nada (test de Common Voice y MLS en español).
- Investigación de soporte: `reports/Combinaciones KWS óptimas ESP32 S3.md` y `research_notes/`.

## Hardware y conexión

| Placa | Puerto | USB ID | Nota |
|---|---|---|---|
| **ESP32-S3** (QFN56 rev 0.2, 16 MB flash, 8 MB PSRAM octal, MAC 44:bd:8d:6b:0d:f8) | COM9 por UART (CH343) o COM8 por USB nativo | `1A86:55D3` / `303A:1001` | **La placa de la tesis** |
| ESP32 clásico (proyecto `detectar_llamadas`) | COM6 (CP210x) | `10C4:EA60` | **No grabar nada en ella** |

- **El USB nativo (COM8) es 3.6 veces más rápido**, pero pierde paquetes de 64 bytes en ráfagas largas (el evaluador reintenta). Después de grabar por COM8, el chip puede quedar en modo descarga: `esptool --chip esp32s3 --port COM8 --before no-reset --after watchdog-reset chip-id`.
- **Si la laptop se suspende, se corta el serie.** Los scripts bloquean la suspensión por inactividad (`SetThreadExecutionState`), pero no la de cerrar la tapa: dejarla enchufada y abierta.

## Entorno

- Compilar y grabar el firmware: `bash scripts/idf.sh build` y `bash scripts/idf.sh -p COM9 -b 921600 flash`. El script quita `MSYSTEM`, porque ESP-IDF rechaza MSys.
- Python de ML: `.venv/` (Python 3.12, torch 2.14 **cu126** sobre la GTX 1650, esp-ppq 1.3.11, sklearn). esp-ppq necesita Python < 3.13.
- Corpus: `S3B_CORPUS=v2` es una **variable de entorno**, no global, para que la vean los workers del DataLoader.
- Entrenamiento en Windows: usar 4 hilos con 3 workers en serie; correr en paralelo es más lento en este CPU de 4 núcleos físicos.

## Mapa del repo

| Ruta | Qué es |
|---|---|
| `firmware/main/` | `main.c` (protocolo y doble enlace), `features.c` (log-mel y MFCC con esp-dsp), `asr.cpp` (ESP-DL KWS) |
| `host/s3bench/` | Cliente serie: `ping`, `selftest`, `run`, autodetección de puerto |
| `corpus/` | Guiones, TTS OneCore, vocabularios, `dialogue_split.json` |
| `train/` | `data.py`, `features.py`, `models.py`, `train_kws.py`, `export_espdl.py`, `eval_device.py`, `dialogue_eval.py`, `train_ctc.py` (sin probar a fondo) |
| `results/` | `device_kws*.md/json`, `dialogue_eval*.json` (estudio preliminar) |
| `data/` (no versionado) | 30k WAV TTS (2.2 GB) y `segments*.npz` (se regeneran) |
| `models/` (no versionado) | Checkpoints, `.espdl` y paquetes |

## Lecciones técnicas (no repetirlas)

1. **esp-dl `pack_espdl_models.py` ordena las rutas como texto.** En Windows, `t500\` queda antes que `t50\`. Leer el índice de la cabecera PDL3 (`export_espdl.packed_names`).
2. **Con muchas clases, int8 necesita ecualización de esp-ppq**: sin ella cae a 19.5%. Para int16 usar `setting=None`; `espdl_setting()` explícito lo empeora.
3. **Un VLA en la pila de 16 KB** desbordaba con 4055 logits: leer el tensor de salida en el lugar.
4. **log-mel con relleno de silencio digital** produce un piso de −13.8 que el modelo no había visto: entrenar con el 30% de ejemplos sin ruido.
5. **Hacer converger antes de concluir "no tiene capacidad"**: DS-CNN con 4055 clases pasó de 33% a 92% con 45 épocas.
6. **`usb_serial_jtag_write_bytes` puede escribir solo una parte**: reintentar hasta escribir todo.
7. **En ESP-IDF, la velocidad de la consola solo se cambia con `UART_CUSTOM`**: la app hace `uart_set_baudrate`.
8. **BC-ResNet (sin SubSpectralNorm) no sobrevive a int8 en ESP-DL**, y TC-ResNet8 sí.

## Comandos útiles

```bash
cd host && python -m s3bench --port COM9 selftest
cd train && S3B_CORPUS=v2 ../.venv/Scripts/python dialogue_eval.py --mode int8sim --only tcresnet8_mfcc13_t300
```
