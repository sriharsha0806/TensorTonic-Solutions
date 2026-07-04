import numpy as np

def mean_squared_error(y_pred, y_true):
    """
    Returns: float MSE
    """
    # Write code here
    N = len(y_true)
    y_pred, y_true = np.asarray(y_pred), np.asarray(y_true)
    return 1/N*(np.sum((y_pred - y_true)**2))
