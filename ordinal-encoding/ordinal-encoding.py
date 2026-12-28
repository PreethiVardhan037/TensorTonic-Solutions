def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    dict = {}
    ans = [0 for i in range(len(values))]

    for i in range(len(ordering)):
        dict[ordering[i]] = i

    idx = 0
    for val in values:
        ans[idx] = dict[val]
        idx += 1

    return ans
    pass