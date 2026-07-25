import os
from pypdf import PdfReader
from docx import Document


def extract_pdf_text(pdf_path):
    """
    Extract text from a PDF resume.
    """
    text = ""

    try:
        reader = PdfReader(pdf_path)

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    except Exception as e:
        print("PDF Error:", e)

    return text


def extract_docx_text(docx_path):
    """
    Extract text from a DOCX resume.
    """
    text = ""

    try:
        document = Document(docx_path)

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

    except Exception as e:
        print("DOCX Error:", e)

    return text


def parse_resume(file_path):
    """
    Detect file type and extract text.
    """

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return extract_pdf_text(file_path)

    elif extension == ".docx":
        return extract_docx_text(file_path)

    else:
        raise ValueError("Unsupported File Format")