import streamlit as st
from google import genai
import os
from dotenv import load_dotenv
from docx import Document
from io import BytesIO

# 1. Load the API key from the .env file
load_dotenv()

# 2. Initialize the client
client = genai.Client()


def create_word_docx(text_content):
    """Converts the AI markdown text into a Word Document."""
    doc = Document()

    # Basic markdown parsing for Word formatting
    for line in text_content.split('\n'):
        if line.startswith('### '):
            doc.add_heading(line.replace('### ', '').strip(), level=3)
        elif line.startswith('## '):
            doc.add_heading(line.replace('## ', '').strip(), level=2)
        elif line.startswith('# '):
            doc.add_heading(line.replace('# ', '').strip(), level=1)
        else:
            doc.add_paragraph(line)

    # Save the document to a virtual file in memory
    file_stream = BytesIO()
    doc.save(file_stream)
    file_stream.seek(0)
    return file_stream


st.set_page_config(page_title="AI Career Builder", layout="wide")
st.title("🚀 AI Resume & Portfolio Builder")

# --- SIDEBAR INPUTS ---
with st.sidebar:
    st.header("Your Details")
    name = st.text_input("Name", "Subhash Kumar")
    role = st.text_input("Target Role", "Data Scientist / AI Engineer")
    education = st.text_input("Education", "B.Sc. in Computer Science & Data Analytics, IIT Patna")
    skills = st.text_area("Skills", "Python, Machine Learning, NLP, Data Mining, SQL")
    exp = st.text_area("Experience", "Data Science Virtual Intern at GUVI × HCL")
    projects = st.text_area("Projects",
                            "- Indian Flight Price Prediction\n- Customer Churn Prediction\n- YouTube Analytics Dashboard")
    generate_btn = st.button("Generate Docs", type="primary")

# --- GENERATION LOGIC ---
if generate_btn:
    prompt = f"""
    Act as an expert technical recruiter. A student ({name}, {education}) is applying for {role}.
    Skills: {skills}. Experience: {exp}. Projects: {projects}.

    Generate 3 distinct sections using markdown:
    ## 1. Tailored Resume
    ## 2. Compelling Cover Letter
    ## 3. Portfolio Website Outline
    """

    with st.spinner("Drafting your tailored documents..."):
        try:
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
            )
            st.success("Documents generated successfully!")

            # Show the result on screen
            st.markdown(response.text)
            st.markdown("---")

            # --- DOWNLOAD BUTTON ---
            docx_file = create_word_docx(response.text)

            st.download_button(
                label="📄 Download Documents as .docx",
                data=docx_file,
                file_name=f"{name.replace(' ', '_')}_Career_Docs.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )

        except Exception as e:
            st.error(f"Error: {e}. Check your .env file and network connection.")