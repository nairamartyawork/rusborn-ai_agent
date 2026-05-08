from utils.llm import generate_text

def generate_topics(domain):
    prompt = f"""
    Generate 10 unique and advanced research paper titles for the domain: {domain}.
    
    Return each title on a new line.
    """

    response = generate_text(prompt)

    if not response:
        return ["Error generating topics"]

    # Convert response into list
    topics = []
    for line in response.split("\n"):
        line = line.strip()

        if line:
            # remove numbering like "1. "
            if "." in line:
                line = line.split(".", 1)[-1].strip()

            topics.append(line)

    # Fallback safety
    if not topics:
        topics = ["AI-based System", "Machine Learning Model", "Deep Learning Approach"]

    return topics