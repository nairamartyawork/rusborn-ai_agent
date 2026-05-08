from utils.llm import generate_text
def generate_suggestions(text):
    prompt = f"""
    Analyze this research paper and give detailed improvements:
    - Technical improvements
    - Writing improvements
    - Research gaps

    {text}
    """
    return generate_text(prompt)