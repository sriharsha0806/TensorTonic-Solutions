def gae(rewards: list, values: list, gamma: float, lam: float) -> list:
    """
    Returns the generalized advantage estimate at every timestep.
    """
    # Write code here
    delta_t = [0]*len(rewards)
    # Compute TD error (delta) at each timestamp:
    for t in range(len(rewards)):
        delta_t[t] = rewards[t] + gamma*values[t+1] - values[t]
    # Compute advantages backwards using the recursive formula:
    Adv = [0]*len(rewards)
    Adv[len(rewards)-1] = delta_t[len(rewards)-1]
    for t in range(len(rewards)-2, -1, -1):
        Adv[t] = delta_t[t] + gamma*lam*Adv[t+1]
    return Adv