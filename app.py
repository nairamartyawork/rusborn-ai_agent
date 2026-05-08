import streamlit as st

from agents.topic_agent import generate_topics
from agents.research_agent import fetch_research_papers
from agents.draft_agent import draft_paper
from agents.formatter_agent import format_paper
from agents.plagiarism_agent import check_plagiarism
from utils.pdf_generator import save_pdf


# =========================
#  PAGE CONFIG
# =========================
st.set_page_config(page_title="Rusborn's Research", layout="wide")
st.title("Rusborn's AI Research Paper Generator")

# =========================
#  SESSION STATE
# =========================
if "topics" not in st.session_state:
    st.session_state.topics = []

if "selected_topic" not in st.session_state:
    st.session_state.selected_topic = None

if "final_paper" not in st.session_state:
    st.session_state.final_paper = None

if "plagiarism_report" not in st.session_state:
    st.session_state.plagiarism_report = None


# =========================
#  STEP 1: USER INPUT
# =========================
st.header("Enter Research Domain")

user_input = st.text_input("Enter your idea/domain")

col1, col2 = st.columns(2)


# =========================
#  GENERATE TOPICS
# =========================
with col1:
    if st.button(" Generate Topics"):
        if not user_input:
            st.warning(" Enter a domain first")
        else:
            with st.spinner("Generating topics..."):
                topics = generate_topics(user_input)

                if not topics:
                    st.error(" Failed to generate topics")
                else:
                    st.session_state.topics = topics
                    st.success(" Topics generated!")


# =========================
#  REGENERATE TOPICS
# =========================
with col2:
    if st.button(" Regenerate Topics"):
        if not user_input:
            st.warning("⚠️ Enter a domain first")
        else:
            with st.spinner("Regenerating topics..."):
                st.session_state.topics = generate_topics(user_input)


# =========================
#  STEP 2: TOPIC SELECTION
# =========================
if st.session_state.topics:
    st.header(" Select Topic")

    selected = st.selectbox(
        "Choose one topic",
        st.session_state.topics
    )

    st.session_state.selected_topic = selected

    st.success(f" Selected Topic: {selected}")


# =========================
#  STEP 3: RUN PIPELINE
# =========================
if st.session_state.selected_topic:

    st.header(" Generate Research Paper")

    if st.button(" Run Full Pipeline"):

        progress = st.progress(0)
        status = st.empty()

        try:
            # -----------------------------
            # STEP 1: FETCH PAPERS
            # -----------------------------
            status.text("🔍 Fetching research papers...")
            papers = fetch_research_papers(st.session_state.selected_topic)
            progress.progress(20)

            # -----------------------------
            # STEP 2: BUILD CONTEXT
            # -----------------------------
            context = ""
            for p in papers:
                if isinstance(p, dict):
                    context += f"{p.get('title','')} {p.get('abstract','')}\n"
                else:
                    context += f"{p}\n"

            # -----------------------------
            # STEP 3: DRAFT GENERATION
            # -----------------------------
            status.text(" Generating draft...")
            draft = draft_paper(st.session_state.selected_topic, context)
            progress.progress(50)

            #  STOP IF FAILED
            if not draft or "" in draft:
                st.error(" Draft generation failed. Try again.")
                st.stop()

            # DEBUG (optional)
            # st.write(draft[:500])

            # -----------------------------
            # STEP 4: FORMAT
            # -----------------------------
            status.text(" Formatting paper...")
            formatted = format_paper(draft, "IEEE")
            progress.progress(70)

            # -----------------------------
            # STEP 5: PLAGIARISM
            # -----------------------------
            status.text(" Checking plagiarism...")
            report = check_plagiarism(formatted)
            progress.progress(90)

            # -----------------------------
            # FINAL STORE
            # -----------------------------
            st.session_state.final_paper = formatted
            st.session_state.plagiarism_report = report

            progress.progress(100)
            status.text(" Completed!")

        except Exception as e:
            st.error(f" Pipeline Error: {str(e)}")


# =========================
# 🔹 STEP 4: OUTPUT DISPLAY
# =========================
if st.session_state.final_paper:

    st.header(" Final Research Paper")

    st.text_area(
        "Generated Paper",
        st.session_state.final_paper,
        height=400
    )

    # -----------------------------
    # DOWNLOAD TXT
    # -----------------------------
    st.download_button(
        " Download as TXT",
        data=st.session_state.final_paper,
        file_name="research_paper.txt"
    )

    # -----------------------------
    # GENERATE PDF
    # -----------------------------
    if st.button(" Generate PDF"):
        save_pdf(st.session_state.final_paper)
        st.success(" PDF saved successfully!")


# =========================
#  PLAGIARISM REPORT
# =========================
if st.session_state.plagiarism_report:

    st.header(" Plagiarism Report")

    st.write(st.session_state.plagiarism_report)