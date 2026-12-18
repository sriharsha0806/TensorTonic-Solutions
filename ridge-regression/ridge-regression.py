import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    # Write code here
    X, y = np.asarray(X), np.asarray(y)
    N = X.shape[1]
    I = np.identity(N)
    w = np.linalg.inv(X.T@X + lam*I)@(X.T@y)
    return w.tolist()