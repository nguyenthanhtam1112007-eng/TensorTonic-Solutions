import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = 0 for an empty batch. Otherwise use max_len or, if omitted, the longest sequence length.
    """
    # Your code here
    m = len(seqs)
    if m == 0:
        return np.empty((0,0), dtype = int)
    if max_len is None:
        n = max(len(seq) for seq in seqs)
    else:
        n = max_len
    result = [[pad_value]*n for _ in range(m)]
    for i in range(m):
        for j in range(min(len(seqs[i]),n)):
            result[i][j] = seqs[i][j]
    return np.array(result, dtype = int)
    pass