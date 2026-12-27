import numpy as np

def extract_features(signal):
    signal = np.asarray(signal, dtype=float)
    if signal.ndim != 1 or signal.size == 0:
        raise ValueError("signal must be a non-empty one-dimensional array")
    if not np.isfinite(signal).all():
        raise ValueError("signal must contain only finite values")

    features = {}

    # 1. Mean Absolute Value
    features["MAV"] = np.mean(np.abs(signal))

    # 2. Root Mean Square
    features["RMS"] = np.sqrt(np.mean(signal ** 2))

    # 3. Standard Deviation
    features["STD"] = np.std(signal)

    # 4. Waveform Length
    features["WL"] = np.sum(np.abs(np.diff(signal)))

    # 5. Zero Crossings
    features["ZC"] = np.sum(
        np.diff(np.sign(signal)) != 0
    )

    # 6. Variance
    features["VAR"] = np.var(signal)

    return features