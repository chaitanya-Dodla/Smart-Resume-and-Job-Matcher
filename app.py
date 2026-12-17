import streamlit as st
from resume_parser import extract_resume_text
from skill_extractor import extract_skills
from job_matcher import match_jobs

st.set_page_config(
    page_title="Smart Resume and Job Matcher",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Smart Resume and Job Matcher")

st.write(
    "Upload your resume and discover suitable job opportunities "
    "using Artificial Intelligence and Machine Learning."
)

st.sidebar.title("Navigation")
st.sidebar.info("AI-Powered Resume Analysis")

uploaded_file = st.file_uploader(
    "Upload Your Resume",
    type=["pdf", "docx"]
)

if uploaded_file is not None:

    try:
        resume_text = extract_resume_text(uploaded_file)

        if not resume_text.strip():
            st.error("No readable text found in this resume.")
            st.stop()

        st.success("Resume uploaded successfully!")

        with st.expander("View Resume Text"):
            st.text(resume_text)

        skills = extract_skills(resume_text)

        st.subheader("Extracted Skills")

        if skills:
            st.write(", ".join(skills))
        else:
            st.warning("No predefined skills detected.")

        if st.button("Find Matching Jobs"):

            results = match_jobs(resume_text, skills)

            st.subheader("Recommended Jobs")

            for result in results:

                st.markdown("---")

                st.subheader(result["Job Role"])

                st.progress(
                    min(result["Match Percentage"] / 100, 1.0)
                )

                st.write(
                    f'Match Score: {result["Match Percentage"]}%'
                )

                st.write(
                    "**Matched Skills:**",
                    ", ".join(result["Matched Skills"]) or "None"
                )

                st.write(
                    "**Missing Skills:**",
                    ", ".join(result["Missing Skills"]) or "None"
                )

    except Exception as error:
        st.error(f"Something went wrong: {error}")
