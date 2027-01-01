def word_count_dict(sentences: list) -> dict:
    """
    Returns a dictionary of token counts.
    """
    # Write code here
    dictionary = {}
    m = len(sentences)
    for i in range(m):
        for item in sentences[i]:
            dictionary[item] = dictionary.get(item, 0) + 1
    return dictionary
    pass