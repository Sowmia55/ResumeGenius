import streamlit as st
from utils import get_gemini_response, extract_text_from_pdf, extract_text_from_docx
from prompts import prompt_template_jd_match, prompt_template_ats_score

# --- Streamlit Page Configuration ---
st.set_page_config(
    page_title="Resume Genius",
    page_icon="🧠",
    layout="centered",
)

# --- App Header ---
st.title("Resume Genius: AI-Powered Analyzer & Enhancer")
st.markdown("""
Welcome to Resume Genius! Upload your resume and an optional job description to get instant, AI-powered feedback. 
Our tool analyzes your resume for ATS-friendliness and matches it against job roles to help you land your dream job.
""")

# --- Input Fields ---
st.header("📝 Input Details")
jd_text = st.text_area("Paste the Job Description (Optional)", height=200)
uploaded_file = st.file_uploader("Upload Your Resume (PDF or DOCX)", type=["pdf", "docx"], help="Please upload your resume in PDF or DOCX format.")


# --- Action Buttons ---
col1, col2 = st.columns(2)
with col1:
    submit_match = st.button("Compare with JD", use_container_width=True)
with col2:
    submit_ats = st.button("Analyze ATS Score", use_container_width=True)


# --- Logic for Button Clicks ---
if submit_match:
    if uploaded_file is not None and jd_text:
        with st.spinner("Analyzing your resume against the Job Description..."):
            if uploaded_file.type == "application/pdf":
                resume_text = extract_text_from_pdf(uploaded_file)
            else:
                resume_text = extract_text_from_docx(uploaded_file)
            
            prompt = prompt_template_jd_match.format(resume_text=resume_text, jd_text=jd_text)
            response = get_gemini_response(prompt)
            
            st.subheader("JD Match Analysis")
            st.markdown(response)
    else:
        st.error("Please upload a resume and paste the job description to compare.")

if submit_ats:
    if uploaded_file is not None:
        with st.spinner("Calculating your ATS Score..."):
            if uploaded_file.type == "application/pdf":
                resume_text = extract_text_from_pdf(uploaded_file)
            else:
                resume_text = extract_text_from_docx(uploaded_file)

            prompt = prompt_template_ats_score.format(resume_text=resume_text)
            response = get_gemini_response(prompt)

            st.subheader("ATS Friendliness Report")
            st.markdown(response)
    else:
        st.error("Please upload a resume to analyze its ATS score.")
