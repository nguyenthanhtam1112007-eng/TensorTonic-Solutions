import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    m = len(A)
    n = len(A[0])
    result = []
    for i in range(n):
        row = []
        for j in range(m):
            row.append(A[j][i])
        result.append(row)
    return np.array(result)
    pass
