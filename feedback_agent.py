from utils.llm import generate_text

def apply_feedback(text, feedback):
    prompt = f"""
    Update this paper based on feedback:

    PAPER:
    {text}

    FEEDBACK:
    {feedback}
    """
    return generate_text(prompt)