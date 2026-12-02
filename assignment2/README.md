# Assignment 2 — Computer Vision I

**Deadline:** 16/12/2026, antes del lab. Se entrega el notebook ejecutable, el HTML exportado y un PDF de hasta 4 slides.

## Estructura
- `data/`: imágenes del enunciado (no se modifican)
- `examples/`: notebooks de ejemplo del profe
- `cv_utils.py`: funciones compartidas (`iou`, `n_components`, ...)
- `notebooks/`: un notebook por ejercicio, para trabajar sin conflictos
- `figures/`: figuras exportadas para la presentación
- `submission/`: notebook final unificado, el HTML y el PDF

## Reparto
| Ejercicio | Responsable | Estado |
|---|---|---|
| Ex1 – Global thresholding | | |
| Ex2 – Adaptive + K-means | | |
| Ex3 – Morphology + area filtering | | |
| Ex4 – Haralick | | |
| Ex5 – SIFT | | |

## Convenciones
- Máscaras: `uint8`, objeto = 255 y fondo = 0 (igual que las GT).
- Rutas relativas: los notebooks de `notebooks/` cargan las imágenes con `../data/...`.
- Antes de commitear, limpiar los outputs de los notebooks de trabajo (`nbstripout`).
