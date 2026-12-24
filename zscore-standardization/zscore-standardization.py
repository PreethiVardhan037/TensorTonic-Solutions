import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    mu = np.mean(X, axis = axis,keepdims = True)
    sig = np.std(X,axis = axis, keepdims = True)
    z = ( X - mu ) / np.maximum(sig,eps)
    return z
    pass