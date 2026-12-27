import numpy as np


def calculate_signal_statistics(signal):
    """Return basic descriptive statistics for a non-empty 1D signal."""
    values = np.asarray(signal, dtype=float)
    if values.ndim != 1 or values.size == 0:
        raise ValueError("signal must be a non-empty one-dimensional array")
    if not np.isfinite(values).all():
        raise ValueError("signal must contain only finite values")

    return {
        "Mean": float(np.mean(values)),
        "Standard deviation": float(np.std(values)),
        "Minimum": float(np.min(values)),
        "Maximum": float(np.max(values)),
        "RMS": float(np.sqrt(np.mean(values**2))),
    }