def percent_change(series: list) -> list:
    """
    Returns the fractional change between consecutive values.
    """
    # Write code here
    n = len(series)
    if n == 0:
        return None
    res = [0]*(n-1)
    for i in range(1,n):
        if series[i-1] == 0: 
            res[i-1] = 0
        else:
            res[i-1] = (series[i] - series[i-1])/series[i-1]
    return res