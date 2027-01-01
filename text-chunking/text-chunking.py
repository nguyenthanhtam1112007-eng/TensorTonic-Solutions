def text_chunking(tokens: list, chunk_size: int, overlap: int) -> list:
    """
    Returns fixed-size token chunks with the requested overlap.
    """
    # Write code here
    result = []
    i = 0
    row = []
    while i < len(tokens):
        if len(row) < chunk_size:
            row.append(tokens[i])
            i += 1
        elif len(row) == chunk_size:
            result.append(row)
            row = []
            i -= overlap
    if row:
        result.append(row)
    return result
    pass