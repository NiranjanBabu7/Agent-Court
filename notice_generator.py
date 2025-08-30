from utils.openai_client import ask_llm

def generate_notice(violation: str, opposing_party: str) -> str:
    prompt = f"Draft a legal complaint notice for {violation} against {opposing_party}."
    return ask_llm(prompt)
