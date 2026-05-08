from utils.llm import generate_text

def generate_code(topic):
    prompt = f"""
    Generate Python code implementation for:

    {topic}

    Include:
    - Algorithm implementation
    - Comments
    - Example input/output
    """
    return generate_text(prompt)