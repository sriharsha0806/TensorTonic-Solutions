from math import floor
def maxpool_forward(X, pool_size, stride):
    """
    Compute the forward pass of 2D max pooling.
    """
    # Write code here
    H, W = len(X), len(X[0])
    H_out, W_out = floor((H - pool_size)/stride) + 1, floor((W - pool_size)/stride) + 1
    out = [[0 for _ in range(W_out)] for _ in range(H_out)]
    for i in range(H_out):
        for j in range(W_out):
            row_start = i*stride
            col_start = j*stride 
            max_value = float("-inf")
            for x in range(pool_size):
                for y in range(pool_size):
                    max_value= max(max_value, X[row_start+x][col_start+y])
            out[i][j] = max_value
    return out
                
                                                            
    