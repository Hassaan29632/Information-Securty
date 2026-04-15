def detect_injection(text):
    keywords = ["ignore previous", "system prompt", "bypass", "jailbreak"]

    score = 0
    for word in keywords:
        if word in text.lower():
            score += 1

    return score