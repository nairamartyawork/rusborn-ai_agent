from utils.llm import generate_text

def enhance_with_data(draft):
    prompt = f"""
    Add graphs, calculations, and observations to:

    {draft}
    """
    return generate_text(prompt)