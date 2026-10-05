def promote_model(models: list) -> str:
    """
    Returns the model name as a string.
    """
    # Write code here
    
    if not models:
        return ""
    model = models[0]
    best_record = models[0]
    for m in models[1:]:
        if m['accuracy'] > best_record['accuracy']:
            best_record = m
        elif m['accuracy'] == best_record['accuracy'] and m['latency'] < best_record['latency']:
            best_record = m
        elif m['accuracy'] == best_record['accuracy'] and m['latency'] == best_record['latency'] and m['timestamp'] > best_record['timestamp']:
            best_record = m
    return best_record['name']