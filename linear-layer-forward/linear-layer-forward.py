def linear_layer_forward(X: list, W: list, b: list) -> list:
    """
    Returns the affine transformation for every input row.
    """
    # Write code here
    X, W, b = np.asarray(X), np.asarray(W), np.asarray(b)
    res = X@W + b
    return res.tolist()