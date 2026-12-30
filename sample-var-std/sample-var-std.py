import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    n = len(x)
    x = np.array(x)
    s_sq = (1/(n-1))*np.sum((x - np.mean(x))**2)
    s = np.sqrt(s_sq)
    dictionary = {"variance": s_sq, "standard_deviation": s}
    return dictionary
    pass