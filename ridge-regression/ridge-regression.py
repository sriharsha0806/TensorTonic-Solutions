import numpy as np 
def ridge_regression(X, y, lam):
    """
    Compute ridge regression weights using the closed-form solution.
    """
    # Write code here
    X, y = np.asarray(X), np.asarray(y)
    D = X.shape[1]
    I = np.eye(D)
    return np.linalg.solve(
        X.T@X + lam*I, 
        X.T@y
    )