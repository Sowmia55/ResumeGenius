import os
import google.generativeai as genai
from dotenv import load_dotenv
import PyPDF2 as pdf
from docx import Document

# Load environment variables from .env file
load_dotenv()

# Configure the Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(input_prompt):
    """
    Communicates with the Gemini Pro model and returns the response.
    """
    try:
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(input_prompt)
        return response.text
    except Exception as e:
        return f"An error occurred: {e}"

def extract_text_from_pdf(uploaded_file):
    """
    Extracts text from an uploaded PDF file.
    """
    reader = pdf.PdfReader(uploaded_file)
    text = ""
    for page in range(len(reader.pages)):
        page = reader.pages[page]
        text += str(page.extract_text())
    return text

def extract_text_from_docx(uploaded_file):
    """
    Extracts text from an uploaded DOCX file.
    """
    document = Document(uploaded_file)
    text = "\n".join([paragraph.text for paragraph in document.paragraphs])
    return text
