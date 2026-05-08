from utils.llm import generate_text

def generate_citations(papers):
    prompt = f"""
    Based on the following research papers, generate properly formatted references.

    Requirements:
    - Use IEEE citation format
    - Include 10–20 references
    - Proper numbering [1], [2], [3], ...

    Papers:
    {papers}
    """

    return generate_text(prompt)