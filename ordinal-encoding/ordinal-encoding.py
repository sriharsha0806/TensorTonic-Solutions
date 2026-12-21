from collections import defaultdict
def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    encoder = defaultdict(str)
    for i, value in enumerate(ordering):
        encoder[value] = i 

    ans = []
    for value in values:
        ans.append(encoder[value])
    return ans
    