import fitz
from docx import Document
from io import BytesIO


def extract_resume_text(uploaded_file):

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):

        pdf = fitz.open(
            stream=uploaded_file.getvalue(),
            filetype="pdf"
        )

        text = ""

        for page in pdf:
            text += page.get_text() + "\n"

        pdf.close()

        return text

    elif file_name.endswith(".docx"):

        document = Document(
            BytesIO(uploaded_file.getvalue())
        )

        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

        return text

    else:
        raise ValueError("Unsupported file format")
