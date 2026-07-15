def hit_rate_at_k(recommendations, ground_truth, k):
    """
    Compute the hit rate at K.
    """
    # Write code here
    res = 0
    for recs in recommendations:
        for rec in recs[:k]:
            if [rec] in ground_truth:
                res += 1
                continue 
    return res/len(recommendations) 
    