# Assignment 2 — Computer Vision I

**Deadline:** 16/12/2026, antes del lab. Se entrega el notebook ejecutable, el HTML exportado y un PDF de hasta 4 slides.

## Estructura
- `data/`: imágenes del enunciado (no se modifican; el notebook las necesita para correr)
- `notebooks/assignment2.ipynb`: notebook único con la Part A (ejercicios 1–3) y la Part B (ejercicios 4–5), ejecutado. Es el que se entrega.
- `submission/assignment2.html`: HTML exportado de ese notebook.
- `figures/`: figuras exportadas para la presentación
- `CV1_2627_Assignment_2.pdf`: enunciado

## Reparto
| Ejercicio | Responsable | Estado |
|---|---|---|
| Ex1 – Global thresholding | Federico | ✅ |
| Ex2 – Adaptive + K-means | Karina | ✅ |
| Ex3 – Morphology + area filtering | Nico | ✅ |
| Ex4 – Haralick | Nico | ✅ |
| Ex5 – SIFT | Karina | ✅ |
| Slides (PDF, ≤ 4) | | ⏳ |

## Convenciones
- Máscaras: `uint8`, objeto = 255 y fondo = 0 (igual que las GT).
- Rutas relativas: el notebook carga las imágenes con `../data/...` y guarda las figuras en `../figures/`.
- Si se cambia el notebook: Restart & Run All, guardar y regenerar el HTML con
  `jupyter nbconvert --to html notebooks/assignment2.ipynb --output-dir submission`.
