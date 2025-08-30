def negotiate(violation: str) -> str:
    strategies = {
        "Payment Breach": "Request immediate settlement within 7 days.",
        "Unfair Termination": "Propose reinstatement or compensation."
    }
    return strategies.get(violation, "Attempt mediation.")
