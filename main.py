from injection_detector import detect_injection
from presidio_handler import analyze_pii
from policy import decide

def main():
    user_input = input("Enter prompt: ")

    score = detect_injection(user_input)
    pii = analyze_pii(user_input)

    decision = decide(score, pii)

    print("Injection Score:", score)
    print("PII Found:", pii)
    print("Decision:", decision)

main()