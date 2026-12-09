def robust_scaling(values: list) -> list:
    """
    Returns values centered by the median and scaled by the interquartile range.
    """
    # Write code here
    if not values: return []
    X = sorted(values)
    n = len(X)

    def median(arr):
        m = len(arr)
        mid = m//2
        if m%2 == 0:
            return (arr[mid-1] + arr[mid])/2
        return arr[mid]

    q2 = median(X)

    if n == 1:
        return [0.0]

    q1 = median(X[:n//2])
    q3 = median(X[(n+1)//2:])
    iqr = q3 - q1 
    if iqr == 0:
        iqr = 1.0 
    return [(value-q2)/iqr for value in values]