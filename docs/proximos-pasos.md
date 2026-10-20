# Próximos pasos (al 2026-10-20)

Orden de ejecución, con responsable y criterio de terminado. **U** = usuario, **C** = Claude.

## Bloque 1 — Fase 1: adaptar el modelo al teléfono (en curso)

| # | Paso | Cómo | Quién | Terminado cuando |
|---|---|---|---|---|
| 1 | Generar los datos telefónicos | Kaggle → importar `f1/nb_build_data.ipynb`, CPU, Internet On, secreto `HF_TOKEN`, cambiar `DATA_REPO`, **Save & Run All (Commit)** (ver `docs/guia-f1-kaggle.md` §1) | U lanza, C revisa logs | ~150 h en `shards/` del repositorio de Hugging Face |
| 2 | Corrida piloto | Importar `f1/nb_train.ipynb`, GPU, `STEPS = 300`, `MAX_HOURS = 1`, Commit; repetir con `STEPS = 600` para probar la reanudación | U lanza, C analiza | Velocidad medida y log con `resumed at step 300` |
| 3 | Entrenamiento | Mismo notebook, `STEPS` según el piloto (~8.000), `MAX_HOURS = 11.3`; se relanza cada vez que termina la sesión hasta completar | U relanza, C supervisa | `oido_es_tel.tnm` subido al repositorio de checkpoints |
| 4 | Evaluar | `f1/eval_f1.sh` en WSL y factor de tiempo real en el S3 | C | Tabla comparada con `results/f1/base/`; criterio de avance evaluado |

## Bloque 2 — En paralelo: datos de evaluación con voz

| # | Paso | Cómo | Quién | Terminado cuando |
|---|---|---|---|---|
| 5 | Nivel B: voces sintéticas | C escribe el script de ElevenLabs con voces de entrenamiento y de prueba separadas y un manifiesto; U crea la cuenta y carga la clave como secreto | C + U | 49 guiones de prueba × 6 voces (y voces de entrenamiento si alcanza el presupuesto) |
| 6 | Nivel C: grabación humana | U consigue 4 personas (2 parejas) y su consentimiento escrito; leen los 49 guiones de prueba, un archivo por turno (C prepara las hojas de lectura y la carpeta) | U | 98 llamadas grabadas |
| 7 | Revisión de etiquetas | Una segunda persona revisa `risk_turn` y `label` de los 49 guiones de prueba | U | Acuerdo entre anotadores calculado |

## Bloque 3 — Fase 2: llegar a tiempo real (resultado central)

| # | Paso | Cómo | Quién |
|---|---|---|---|
| 8 | Diseñar modelos de 7M y 4M parámetros | Menos capas o menor dimensión, mismo tokenizador y operadores que el motor de Oído | C |
| 9 | Destilar desde el modelo de la Fase 1 | Notebook de Kaggle nuevo (mismo esquema de reanudación) | C diseña, U lanza |
| 10 | Medir en el S3 | Factor de tiempo real y error de palabras de cada tamaño | C |

**Criterio:** al menos un modelo con factor de tiempo real menor a 1 en el chip (Hipótesis 1).

## Bloque 4 — Fases 3 a 5

| # | Paso | Quién |
|---|---|---|
| 11 | Fase 3: comparar log-Mel, MFCC y PCEN sobre el modelo de la Fase 2 (requiere cambiar el front-end del motor) | C |
| 12 | Fase 4: comparar 32, 8 y 4 bits | C |
| 13 | Fase 5: llamadas de los niveles B y C → S3 transcribiendo → detector de fraude; detección temprana y curva error → detección | C |
| 14 | Redacción del paper | C + U |

## Lo que necesita el usuario, en orden

1. **Ahora:** lanzar el paso 1 en Kaggle y avisar cuando corra, o pegar el error si falla.
2. **Esta semana:** conseguir las 4 personas para el nivel C y decidir si se usa ElevenLabs (cuenta y presupuesto).
3. **Durante la Fase 1:** relanzar el notebook de entrenamiento cuando termine cada sesión de Kaggle.
