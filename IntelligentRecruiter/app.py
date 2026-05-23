import streamlit as st
import pandas as pd
import PyPDF2
import re

# ---------------- PAGE SETTINGS ---------------- #

st.set_page_config(
    page_title="Intelligent Recruiter",
    page_icon="🧠",
    layout="wide"
)

# ---------------- SKILLS DATABASE ---------------- #

SKILLS = [
    "python", "java", "c++", "c", "html", "css", "javascript",
    "sql", "excel", "power bi", "machine learning", "artificial intelligence",
    "ai", "data analysis", "networking", "ccna", "linux",
    "cybersecurity", "cloud", "aws", "azure", "docker",
    "communication", "teamwork", "leadership", "problem solving",
    "project management"
]


# ---------------- FUNCTIONS ---------------- #

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_pdf_text(uploaded_file):
    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    text = ""

    for page in pdf_reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + " "

    return clean_text(text)


def find_skills(text):
    found_skills = []

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)

    return found_skills


def calculate_match_score(job_skills, resume_skills):
    if len(job_skills) == 0:
        return 0

    matched = set(job_skills).intersection(set(resume_skills))

    score = (len(matched) / len(job_skills)) * 100

    return round(score, 2)


def get_recommendation(score):
    if score >= 80:
        return "Excellent Match"
    elif score >= 60:
        return "Good Match"
    elif score >= 40:
        return "Average Match"
    else:
        return "Weak Match"


# ---------------- HEADER ---------------- #

st.title("🧠 Intelligent Recruiter")
st.subheader("AI-Based Resume Screening and Candidate Ranking")

st.write(
    "Upload candidate resumes and compare them against a job description."
)

st.divider()

# ---------------- INPUT SECTION ---------------- #

left_column, right_column = st.columns(2)

with left_column:
    st.subheader("📌 Job Description")

    job_description = st.text_area(
        "Paste the job description here",
        height=250,
        placeholder="Example: Looking for a Network Engineer with CCNA, Python, networking, Linux knowledge..."
    )

with right_column:
    st.subheader("📄 Upload Candidate Resumes")

    uploaded_resumes = st.file_uploader(
        "Upload PDF resumes",
        type=["pdf"],
        accept_multiple_files=True
    )

st.divider()

# ---------------- ANALYSIS ---------------- #

if st.button("Analyze Candidates", use_container_width=True):

    if not job_description:
        st.warning("Please enter a job description.")

    elif not uploaded_resumes:
        st.warning("Please upload at least one resume.")

    else:

        cleaned_job_text = clean_text(job_description)

        job_skills = find_skills(cleaned_job_text)

        if len(job_skills) == 0:
            st.error("No recognized skills were found in the job description.")

        else:

            results = []

            for resume in uploaded_resumes:

                resume_text = extract_pdf_text(resume)

                resume_skills = find_skills(resume_text)

                matched_skills = list(
                    set(job_skills).intersection(set(resume_skills))
                )

                missing_skills = list(
                    set(job_skills).difference(set(resume_skills))
                )

                score = calculate_match_score(
                    job_skills,
                    resume_skills
                )

                recommendation = get_recommendation(score)

                results.append({
                    "Candidate": resume.name,
                    "Score (%)": score,
                    "Recommendation": recommendation,
                    "Matched Skills": ", ".join(matched_skills),
                    "Missing Skills": ", ".join(missing_skills)
                })

            df = pd.DataFrame(results)

            df = df.sort_values(
                by="Score (%)",
                ascending=False
            )

            df.reset_index(drop=True, inplace=True)

            df.index += 1

            # ---------------- RESULTS ---------------- #

            st.success("Analysis completed successfully.")

            st.subheader("🏆 Candidate Ranking")

            st.dataframe(
                df,
                use_container_width=True
            )

            # Best candidate

            top_candidate = df.iloc[0]

            st.subheader("⭐ Best Candidate")

            st.info(
                f"""
                Candidate: {top_candidate['Candidate']}

                Match Score: {top_candidate['Score (%)']}%

                Recommendation:
                {top_candidate['Recommendation']}
                """
            )

            # Download report

            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="⬇ Download Candidate Report",
                data=csv,
                file_name="candidate_report.csv",
                mime="text/csv",
                use_container_width=True
            )

# ---------------- FOOTER ---------------- #

st.divider()

st.caption(
    "Built for AI Marathon 2026 - Intelligent Recruiter"
)