def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """
    # Write code here
    result = []
    set_stopwords = set(stopwords)
    for item in tokens:
        if item not in stopwords:
            result.append(item)
    return result
    pass