import numpy as np

def matrix_factorization_sgd_step(U: list, V: list, r: float, lr: float, reg: float) -> list:
    """
    Returns the updated user and item vectors in a two-item list.
    """
    # Write code here
    e = r - np.dot(U,V)
    U_new, V_new = [0]*len(U), [0]*len(V)
    for i in range(len(U)):
        U_new[i] = U[i] + lr*(e*V[i] - reg*U[i])
        V_new[i] = V[i] + lr*(e*U[i] - reg*V[i])
    return U_new, V_new