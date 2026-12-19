
from pathlib import Path

from document_processing.docx_reader import (
    extract_text_from_docx
)


def test_docx_extraction():

    project_root = Path(__file__).resolve().parents[1]

    docx_path = (
        project_root
        / "sample_documents"
        / "sample_requirements.docx"
    )

    extracted_text = extract_text_from_docx(str(docx_path))

    print("\nEXTRACTED DOCX TEXT")
    print("=" * 40)
    print(extracted_text)

    # Validate paragraph extraction
    assert "REQ-001" in extracted_text
    assert "REQ-002" in extracted_text

    # Validate table extraction
    assert "REQ-003" in extracted_text
    assert "REQ-004" in extracted_text

    print("\nDOCX extraction test passed!")


if __name__ == "__main__":
    test_docx_extraction()
