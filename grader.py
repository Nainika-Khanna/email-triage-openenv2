VALID_LABELS = ["billing", "account", "sales", "technical", "spam"]

def grade(predicted, correct):
    predicted = predicted.strip().lower()
    if predicted in VALID_LABELS:
        return 1.00 if predicted == correct else 0.00
    return 0.00