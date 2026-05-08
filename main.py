from agents.topic_agent import generate_topics
from agents.research_agent import research_pipeline
from agents.draft_agent import draft_paper
from agents.suggestion_agent import generate_suggestions
from agents.refinement_agent import refine_paper
from agents.code_agent import generate_code
from agents.qa_agent import generate_qa
from agents.citation_agent import generate_citations
from agents.formatter_agent import format_paper
from agents.plagiarism_agent import check_plagiarism
from utils.pdf_generator import save_pdf


def run_pipeline():
    print(" RUSBORN'S AI RESEARCH PAPER AGENT STARTED\n")

    # =========================
    #  STEP 1: USER INPUT
    # =========================
    user_input = input("Enter your research domain/idea: ")

    # =========================
    #  STEP 2: TOPIC LOOP
    # =========================
    while True:
        print("\n Generating Topics...")

        topics = generate_topics(user_input)

        if not topics:
            print(" Error generating topics. Retrying...")
            continue

        print("\nSuggested Topics:\n")
        for i, topic in enumerate(topics, 1):
            print(f"{i}. {topic}")

        choice = input("\nAre you satisfied? (yes/no): ").strip().lower()

        if choice == "yes":
            break
        else:
            print("\n Regenerating new topics...\n")

    # =========================
    #  STEP 3: TOPIC SELECTION
    # =========================
    selected_topic = input("\nEnter selected topic: ")

    if selected_topic not in topics:
        print(" Invalid topic, selecting first automatically.")
        selected_topic = topics[0]

    print(f"\n Selected Topic: {selected_topic}")

    # =========================
    #  STEP 4: RESEARCH (RAG)
    # =========================
    print("\n Running Research Pipeline (RAG)...")
    context, papers = research_pipeline(selected_topic)

    if not context:
        print(" No research context found. Proceeding with limited data.")

    # =========================
    #  STEP 5: DRAFT
    # =========================
    print("\n Generating Draft...")
    draft = draft_paper(selected_topic, context)

    if not draft or "" in draft:
        print(" Draft generation failed. Exiting.")
        return

    # =========================
    #  STEP 6: SUGGESTIONS
    # =========================
    print("\n Generating Suggestions...")
    suggestions = generate_suggestions(draft)

    # =========================
    #  STEP 7: REFINEMENT
    # =========================
    print("\n Refining Paper...")
    refined = refine_paper(draft)

    # =========================
    #  STEP 8: CODE GENERATION
    # =========================
    print("\n Generating Code...")
    code = generate_code(selected_topic)

    # =========================
    #  STEP 9: Q&A
    # =========================
    print("\n Generating Q&A...")
    qa = generate_qa(refined)

    # =========================
    #  STEP 10: CITATIONS
    # =========================
    print("\n Generating Citations...")
    citations = generate_citations(papers)

    # =========================
    #  STEP 11: COMBINE
    # =========================
    final_text = (
        refined
        + "\n\n--- CODE ---\n" + code
        + "\n\n--- Q&A ---\n" + qa
        + "\n\n--- REFERENCES ---\n" + citations
    )

    # =========================
    #  STEP 12: FORMAT
    # =========================
    print("\n Formatting Paper (IEEE)...")
    formatted = format_paper(final_text, "IEEE")

    # =========================
    #  STEP 13: PLAGIARISM
    # =========================
    print("\n Checking Plagiarism...")
    report = check_plagiarism(formatted)

    print("\nPlagiarism Report:")
    print("------------------")
    print(report)

    # =========================
    #  STEP 14: SAVE PDF
    # =========================
    print("\n📥 Saving PDF...")
    save_pdf(formatted)

    print("\n SUCCESS: Research Paper Generated Successfully!")


# =========================
#  ENTRY POINT
# =========================
if __name__ == "__main__":
    run_pipeline()