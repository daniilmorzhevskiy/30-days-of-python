# Векторизация массивов в NumPy.
# ndarray -> https://numpy.org/doc/stable/reference/arrays.ndarray.html
# mean(axis) -> https://numpy.org/doc/stable/reference/generated/numpy.mean.html
import numpy as np

def row_means(matrix):
    return np.asarray(matrix, dtype=float).mean(axis=1)
