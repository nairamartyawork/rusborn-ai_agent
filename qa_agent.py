from utils.llm import generate_text

def generate_qa(text):
    prompt = f"""
    Based on the following research paper content, generate 10 detailed questions and answers 
    that can help in viva, presentation, or interview.

    Content:
    {text}
    """

    return generate_text(prompt)