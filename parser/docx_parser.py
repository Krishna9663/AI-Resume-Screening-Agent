from docx import Document

def read_docx(uploaded_file):
    """
    Read text from an uploaded DOCX file.
    """

    document = Document(uploaded_file)

    text = ""

    for para in document.paragraphs:
        text += para.text + "\n"

    return text