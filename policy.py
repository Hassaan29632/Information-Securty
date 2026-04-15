def decide(score, pii_results):
    
    if score >= 2:
        return "BLOCK"
    
    elif len(pii_results) > 0:
        return "MASK"
    
    else:
        return "ALLOW"