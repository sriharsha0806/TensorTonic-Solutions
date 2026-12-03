import numpy as np

def replay_buffer_sample(buffer: list, batch_size: int, seed: int) -> list:
    """
    Returns a deterministic sample of transitions.
    """
    # Write code here
    state = np.random.RandomState(seed)
    indexes = state.choice(len(buffer), batch_size, replace=False)
    ans = []
    for idx in indexes:
        ans.append(buffer[idx])
    return ans
    