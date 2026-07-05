import numpy as np

def matrix_inverse(A):
    """
    Returns: A_inv of shape (n, n) such that A @ A_inv ≈ I
    """
    # Write code here
    A = np.asarray(A)
    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        return None
    I = np.eye(A.shape[0])
    try:
        # numpy linear algebra does not handle edge case, where A is singular matrix
        return np.linalg.solve(A, I) 
    except np.linalg.LinAlgError:
        return None