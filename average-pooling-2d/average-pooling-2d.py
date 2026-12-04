def average_pooling_2d(X: list, pool_size: int) -> list:
    """
    Returns non-overlapping average-pooled windows.
    """
    # Write code here
    m, n = len(X), len(X[0])
    H, W = m//pool_size, n//pool_size
    out = [[0 for _ in range(W)] for _ in range(H)]

    for i in range(H):
        for j in range(W):
            for a in range(pool_size):
                for b in range(pool_size):
                    out[i][j] += X[i*pool_size + a][j*pool_size + b]
            out[i][j] *= 1/(pool_size*pool_size)
    return out
            