import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    # Write code here
    x_max = np.max(X,axis = axis,keepdims = True)
    x_min = np.min(X, axis = axis, keepdims = True)

    diff = (x_max - x_min)

    x_d = np.where(diff <= eps, 0, (X - x_min) / np.maximum(diff,eps) )

    return x_d
    
    pass