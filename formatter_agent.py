def format_paper(text, template):
    if template == "IEEE":
        return f"IEEE FORMAT\n\n{text}"
    elif template == "Springer":
        return f"SPRINGER FORMAT\n\n{text}"
    elif template == "IJIRT":
        return f"IJIRT FORMAT\n\n{text}"
    return text