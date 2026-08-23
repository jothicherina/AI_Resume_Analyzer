import os
from pypdf import PdfReader
from docx import Document


def extract_text_from_pdf(file_path):
    """
    Extract text from a PDF resume.
    """

    text = ""

    reader = PdfReader(file_path)

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def extract_text_from_docx(file_path):
    """
    Extract text from a DOCX resume.
    """

    text = ""

    document = Document(file_path)

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def extract_resume_text(file_path):
    """
    Detect the file type and extract resume text.
    """

    file_extension = os.path.splitext(file_path)[1].lower()

    if file_extension == ".pdf":
        return extract_text_from_pdf(file_path)

    elif file_extension == ".docx":
        return extract_text_from_docx(file_path)

    else:
        raise ValueError(
            "Unsupported file type. Please upload a PDF or DOCX file."
        )


if __name__ == "__main__":

    file_path = input("Enter the path of your resume: ")

    try:
        resume_text = extract_resume_text(file_path)

        print("\n========== EXTRACTED RESUME TEXT ==========\n")

        print(resume_text)

        print("\n============================================")

    except Exception as e:
        print("Error:", e)