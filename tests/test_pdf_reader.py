
from pathlib import Path

from document_processing.pdf_reader import (
    extract_text_from_pdf
)


def test_pdf_extraction():

    project_root = Path(__file__).resolve().parents[1]

    pdf_path = (
        project_root
        / "sample_documents"
        / "sample_requirements.pdf"
    )

    extracted_text = extract_text_from_pdf(str(pdf_path))

    print("\nEXTRACTED PDF TEXT")
    print("=" * 40)
    print(extracted_text)

    assert extracted_text.strip(), "No text extracted from PDF"

    assert "REQ-001" in extracted_text
    assert "REQ-002" in extracted_text

    print("\nPDF extraction test passed!")


if __name__ == "__main__":
    test_pdf_extraction()
