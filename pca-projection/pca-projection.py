import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """
    # Write code here
    X = np.asarray(X, dtype=float)
    n, d = X.shape
    mean = np.mean(X, axis=0)
    X_c = X - mean 
    covariance = (X_c.T@X_c)/(n-1)
    eigenvalues, eigenvectors = np.linalg.eigh(covariance)
    indices = np.argsort(eigenvalues)[::-1]
    eigenvectors = eigenvectors[:, indices]

    W = eigenvectors[:, :k]
    X_projected = X_c@W
    return X_projected.tolist()