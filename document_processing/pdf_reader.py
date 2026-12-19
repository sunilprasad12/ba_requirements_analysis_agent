
from pypdf import PdfReader


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text from a PDF document.

    Args:
        file_path: Path to the PDF file.

    Returns:
        Extracted text from all PDF pages.
    """

    reader = PdfReader(file_path)

    extracted_text = []

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text()

        if page_text:
            extracted_text.append(
                f"Page {page_number}\n{page_text}"
            )

    return "\n\n".join(extracted_text)
