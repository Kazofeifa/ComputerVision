"""Funciones compartidas del Assignment 2 (Computer Vision I).

Convención de máscaras: arrays 2D, objeto = 255 (o True), fondo = 0,
igual que las GT de data/*_gt.png.

Antes de entregar, copiar estas funciones dentro de submission/Assignment2.ipynb
para que el notebook final corra solo.
"""
import numpy as np
import cv2


def iou(mask, gt):
    """Intersection over Union entre una máscara binaria y la ground truth."""
    raise NotImplementedError


def n_components(mask):
    """Cantidad de connected components de foreground (8-connectivity, sin contar el fondo)."""
    raise NotImplementedError


def evaluate(mask, gt):
    """Devuelve (IoU, #componentes) para una máscara."""
    raise NotImplementedError
