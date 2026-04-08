from pdfminer.high_level import extract_text
from docx import Document
import io
import re


def clean_text(text):
    """
    Cleans extracted text by removing extra spaces and blank lines.
    """
    if not text:
        return "No text found."

    # Replace multiple spaces/tabs with a single space
    text = re.sub(r"[ \t]+", " ", text)

    # Replace 3 or more newlines with just 2
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove spaces around newlines
    text = re.sub(r" *\n *", "\n", text)

    return text.strip()


def extract_text_from_pdf(uploaded_file):
    """
    Reads text from a PDF file uploaded through Streamlit.
    """
    try:
        uploaded_file.seek(0)
        text = extract_text(uploaded_file)
        return clean_text(text)
    except Exception as e:
        return f"Error reading PDF: {e}"


def extract_text_from_docx(uploaded_file):
    """
    Reads text from a DOCX file uploaded through Streamlit.
    """
    try:
        uploaded_file.seek(0)
        doc = Document(io.BytesIO(uploaded_file.read()))
        paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
        text = "\n".join(paragraphs)
        return clean_text(text)
    except Exception as e:
        return f"Error reading DOCX: {e}"


def extract_file_text(uploaded_file):
    """
    Detects file type and extracts text.
    """
    if uploaded_file is None:
        return ""

    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)
    elif filename.endswith(".docx"):
        return extract_text_from_docx(uploaded_file)
    else:
        return "Unsupported file type. Please upload PDF or DOCX."