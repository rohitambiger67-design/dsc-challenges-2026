
"""
vectorized_ops.py — High-Performance NumPy Mathematical Kernels
Data Science Club (DSC KLE) — Sprint Challenge Week 2
"""

import hashlib
import numpy as np

# ==============================================================================
# RECRUIT IDENTIFIER
# ==============================================================================

STUDENT_USN = "01FE25BCI061"


def get_student_seed(usn: str) -> int:
    """Generates a deterministic integer seed from a student USN."""
    h = hashlib.md5(usn.strip().upper().encode("utf-8")).hexdigest()
    return int(h[:8], 16) % 100000


def euclidean_distance_loop(a: np.ndarray, b: np.ndarray) -> float:
    """Computes Euclidean distance using pure Python loops."""
    assert len(a) == len(b), "Arrays must be of identical length"
    total = 0.0

    for i in range(len(a)):
        diff = a[i] - b[i]
        total += diff * diff

    return float(total ** 0.5)


# TASK 1: Vectorized Euclidean Distance

def euclidean_distance_vectorized(a: np.ndarray, b: np.ndarray) -> float:
    """
    Computes Euclidean distance using vectorized NumPy operations.
    No Python loops are used.
    """
    return float(np.linalg.norm(a - b))


# TASK 2: Pairwise Distance Matrix

def pairwise_distance_matrix(X: np.ndarray) -> np.ndarray:
    """
    Computes all pairwise Euclidean distances using broadcasting.

    Input shape: (N, D)
    Output shape: (N, N)
    """
    diff = X[:, np.newaxis, :] - X[np.newaxis, :, :]
    return np.sqrt(np.sum(diff ** 2, axis=-1))


# TASK 3: Ordinary Least Squares

def fit_ols(X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """
    Computes Ordinary Least Squares weights using the
    pseudo-inverse and matrix multiplication.

    Output shape: (D,)
    """
    theta = np.linalg.pinv(X.T @ X) @ X.T @ y
    return theta.ravel()
