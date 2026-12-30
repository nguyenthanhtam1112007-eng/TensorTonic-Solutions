import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    X = np.array(X, dtype = float)
    X_mean = np.mean(X, axis = axis, keepdims = True)
    X_std = np.std(X, axis = axis, keepdims = True)
    Z = (X-X_mean)/np.maximum(X_std, eps)
    Z = np.where(X_std <= eps, 0, Z)
    return Z
    pass