# Assignment 2 — Computer Vision I

Segmentación (Part A, ejercicios 1–3) y descriptores de features (Part B, ejercicios 4–5) con Python y OpenCV. Todo el código está en un único notebook.

## Contenido

```
assignment2/
├── data/                    # imágenes de entrada y ground truth (no modificar)
├── notebooks/
│   └── assignment2.ipynb    # notebook principal (Part A + Part B)
├── figures/                 # figuras que genera el notebook
├── submission/
│   ├── assignment2.html     # notebook exportado a HTML
│   └── CV_Assignment2_slides_v2.pdf   # presentación (4 slides)
└── CV1_2627_Assignment_2.pdf          # enunciado
```

## Requisitos

- Python 3.10 o superior
- Paquetes: `opencv-python` (4.4+, para `cv2.SIFT_create`), `numpy`, `matplotlib`, `scikit-image`, `jupyter`

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install opencv-python numpy matplotlib scikit-image jupyter
```

## Cómo correrlo

El notebook usa rutas relativas (`../data/` para leer y `../figures/` para guardar), así que hay que abrirlo desde la carpeta `notebooks/`:

```bash
cd assignment2/notebooks
jupyter notebook assignment2.ipynb
```

Después: **Kernel → Restart & Run All**. Las figuras `haralick_features.png`, `brick_directionality.png` y `sift_robustness.png` se regeneran en `figures/`.

## Regenerar el HTML

Desde `assignment2/`, después de correr y guardar el notebook:

```bash
jupyter nbconvert --to html notebooks/assignment2.ipynb --output-dir submission
```

## Notas

- Las máscaras binarias son `uint8`, con objeto = 255 y fondo = 0, igual que las ground truth de `data/`.
