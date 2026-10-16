# Guía para correr la Fase 1 en Kaggle (y Colab como respaldo)

Los notebooks están en `f1/` y se regeneran con `python f1/make_notebooks.py`. Son autocontenidos: no necesitan acceso al repositorio privado de GitHub.

## 0. Preparación (una sola vez)

1. **Kaggle:** crear la cuenta y **verificar el teléfono** (Settings → Phone verification). Sin eso no hay GPU ni acceso a internet desde los notebooks.
2. **Hugging Face:** crear la cuenta y un **token de escritura** (Settings → Access Tokens → New token → Write).
3. En cada notebook de Kaggle: **Add-ons → Secrets → Add secret**, nombre `HF_TOKEN`, valor el token. En Colab: el ícono de la llave → `HF_TOKEN`.
4. **No pegues el token en ninguna celda ni en el chat.** El código lo lee del secreto.

Los repositorios de Hugging Face (datos y checkpoints) se crean solos como **privados** la primera vez.

## 1. Datos telefónicos (tarea T2) — Kaggle en CPU

1. Kaggle → **Create → New Notebook → File → Import Notebook** → subir `f1/nb_build_data.ipynb`.
2. Panel derecho: **Accelerator: None (CPU)** e **Internet: On**.
3. En la segunda celda, cambiar `DATA_REPO = "CHANGE_ME/s3-asr-f1-data"` por `tu-usuario/s3-asr-f1-data`.
4. **Save Version → Save & Run All (Commit)**. Corre en segundo plano y se puede cerrar el navegador.
5. Si termina por tiempo antes de completar las ~150 h, se vuelve a lanzar igual: los fragmentos ya subidos se saltean.

Lo terminado se ve en `https://huggingface.co/datasets/tu-usuario/s3-asr-f1-data`, carpeta `shards/`.

## 2. Corrida piloto (tarea T3) — Kaggle en GPU

1. Importar `f1/nb_train.ipynb`.
2. **Accelerator: GPU T4 x2 o P100**, e **Internet: On**.
3. En la celda de parámetros: `DATA_REPO`, `CKPT_REPO = "tu-usuario/s3-asr-f1-ckpt"`, **`STEPS = 300`** y **`MAX_HOURS = 1`**.
4. **Save & Run All (Commit)**.
5. Al terminar, revisar en el log:
   - la velocidad (pasos por minuto) y que no haya errores de memoria; si los hay, bajar `BATCH_SEC`;
   - que aparezca `[hub_sync] uploaded ckpt.pt`.
6. **Prueba de reanudación:** lanzar otra vez el mismo notebook con `STEPS = 600`. Tiene que decir `resumed at step 300`.

## 3. Entrenamiento (tarea T4)

1. Con la velocidad del piloto, fijar `STEPS` (por ejemplo, 8.000) y `MAX_HOURS = 11.3`.
2. **Save & Run All (Commit)**. Cuando termina la sesión, **se vuelve a lanzar el mismo notebook**: retoma desde el último checkpoint. Se repite hasta llegar a `STEPS`.
3. La última celda exporta el modelo a `oido_es_tel.tnm` y lo sube al repositorio de checkpoints.

## 4. Colab como respaldo

Si se agota la cuota semanal de Kaggle, el mismo `nb_train.ipynb` corre en Colab (Entorno de ejecución → T4). Retoma desde Hugging Face Hub con el mismo `CKPT_REPO`. Hay que dejar la pestaña abierta, porque Colab corta tras ~90 minutos de inactividad.

## 5. Evaluación (tarea T5) — en tu PC

```bash
# bajar oido_es_tel.tnm del repositorio de checkpoints, después en WSL:
bash /mnt/d/proyectos/proyecto/s3-context-limit-benchmark/f1/eval_f1.sh <ruta>/oido_es_tel.tnm tel
```

Se compara contra `results/f1/base/` (el modelo sin adaptar, mismas condiciones).
