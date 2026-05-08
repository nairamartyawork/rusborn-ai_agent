# agents/draft_agent.py
from utils.llm import generate_text


# ===============================
# 🔹 PROMPT BUILDER
# ===============================
def build_prompt(topic: str, context: str = "") -> str:
    return f"""
You are an expert academic researcher.

Write a HIGH-QUALITY research paper on:

TOPIC:
{topic}

CONTEXT:
{context}

STRICT RULES:
- Formal academic tone
- No repetition
- Deep technical explanation
- Realistic content

SECTIONS:
Title
Abstract (150-250 words)
Keywords
Introduction
Literature Review
Problem Statement
Objectives
Methodology
System Architecture
Mathematical Model
Algorithm
Implementation
Results & Analysis
Performance Evaluation
Comparison
Advantages
Limitations
Future Work
Conclusion

Return structured formatted content.
"""


# ===============================
# 🔹 SINGLE DRAFT GENERATION
# ===============================
def generate_single_draft(topic: str, context: str = "") -> str:
    try:
        prompt = build_prompt(topic, context)
        response = generate_text(prompt)

        if not response or "error" in response.lower():
            return None

        return response

    except Exception:
        return None


# ===============================
# 🔹 QUALITY SCORING (LLM BASED)
# ===============================
def score_draft(draft: str) -> int:
    try:
        prompt = f"""
Evaluate this research paper draft from 1 to 10 based on:
- Clarity
- Depth
- Structure
- Academic quality

ONLY return a number.

DRAFT:
{draft[:2000]}
"""

        score = generate_text(prompt)

        return int(''.join(filter(str.isdigit, score))) if score else 0

    except:
        return 0


# ===============================
# 🔹 MULTI-VERSION GENERATION
# ===============================
def generate_multi_versions(topic: str, context: str = ""):
    drafts = []

    print("🔄 Generating A-level drafts...")

    # A1 → A6 (6 drafts)
    for i in range(6):
        draft = generate_single_draft(topic, context)
        if draft:
            drafts.append(draft)

    # Score A drafts
    scored = [(d, score_draft(d)) for d in drafts]
    scored.sort(key=lambda x: x[1], reverse=True)

    # B-level (top 3)
    print("🔽 Selecting top B-level drafts...")
    b_level = [d for d, _ in scored[:3]]

    # C-level refinement
    print("🔼 Refining into C-level drafts...")
    c_level = []

    for draft in b_level[:2]:
        improved = refine_draft(draft)
        if improved:
            c_level.append(improved)

    return c_level


# ===============================
# 🔹 REFINEMENT STEP
# ===============================
def refine_draft(draft: str) -> str:
    try:
        prompt = f"""
Improve this research paper:
- Better clarity
- Better structure
- More academic depth

Paper:
{draft}
"""
        return generate_text(prompt)

    except:
        return draft


# ===============================
# 🔹 FINAL SELECTION
# ===============================
def select_best(drafts):
    best = None
    best_score = -1

    for d in drafts:
        score = score_draft(d)
        if score > best_score:
            best_score = score
            best = d

    return best


# ===============================
# 🔹 MAIN ENTRY FUNCTION
# ===============================
def draft_paper(topic: str, context: str = "") -> str:
    """
    FINAL PRODUCTION ENTRY
    """

    print("🚀 Starting Multi-Version Draft Generation...")

    versions = generate_multi_versions(topic, context)

    if not versions:
        return "❌ Draft generation failed completely."

    best = select_best(versions)

    if not best:
        return "❌ Failed to select best draft."

    return best