import math

def ucb1_scores(Q: list, N: list, t: int, c: float) -> list:
    """
    Returns one UCB score per arm. Rounding to four decimals is optional.
    """
    scores = []
    for q,n in zip(Q,N):
        if n == 0:
            scores.append(float("inf"))
        else:
            scores.append(q + c*math.sqrt(math.log(t)/n))
    return scores
    