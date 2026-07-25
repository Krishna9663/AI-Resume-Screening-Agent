import os

from parser.pdf_parser import read_pdf
from parser.docx_parser import read_docx
from parser.txt_parser import read_txt


def extract_text(uploaded_file):
    """
    Extract text from an uploaded PDF, DOCX or TXT file.
    """

    extension = os.path.splitext(uploaded_file.name)[1].lower()

    if extension == ".pdf":
        return read_pdf(uploaded_file)

    elif extension == ".docx":
        return read_docx(uploaded_file)

    elif extension == ".txt":
        return read_txt(uploaded_file)

    else:
        raise ValueError(f"Unsupported file format: {extension}")