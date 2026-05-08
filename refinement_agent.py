from utils.llm import generate_text


def refine_paper(draft: str) -> str:
    """
    Refines the research paper by improving:
    - clarity
    - structure
    - academic tone
    """

    try:
        prompt = f"""
You are an expert academic writer.

Improve and refine the following research paper:

- Enhance clarity and readability
- Improve academic tone
- Fix grammar and structure
- Keep meaning same
- Do NOT shorten content
- Make it publication-ready

-----------------------
{draft}
-----------------------

Return full refined paper.
"""

        response = generate_text(prompt)

        if not response or "error" in response.lower():
            return draft  # fallback

        return response

    except Exception as e:
        print("Refinement Error:", e)
        return draft