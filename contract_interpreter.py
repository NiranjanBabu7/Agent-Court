from utils.openai_client import ask_llm

def interpret_contract(text: str) -> dict:
    prompt = f"Extract obligations, payment terms, deadlines from this contract:\n\n{text}"
    response = ask_llm(prompt)
    return {"analysis": response}
