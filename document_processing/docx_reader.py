
from docx import Document


def extract_text_from_docx(file_path: str) -> str:
    """
    Extract text from a Word document.

    Args:
        file_path: Path to the DOCX file.

    Returns:
        Extracted text from the document.
    """

    document = Document(file_path)

    extracted_text = []

    # Extract paragraphs
    for paragraph in document.paragraphs:

        paragraph_text = paragraph.text.strip()

        if paragraph_text:
            extracted_text.append(paragraph_text)

    # Extract tables
    for table in document.tables:

        for row in table.rows:

            row_text = [
                cell.text.strip()
                for cell in row.cells
            ]

            extracted_text.append(
                " | ".join(row_text)
            )

    return "\n\n".join(extracted_text)
