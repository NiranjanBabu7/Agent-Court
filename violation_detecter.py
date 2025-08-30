def detect_violation(contract_terms: dict, user_input: str) -> str:
    if "payment delay" in user_input.lower():
        return "Payment Breach"
    if "termination" in user_input.lower():
        return "Unfair Termination"
    return "No Violation"
