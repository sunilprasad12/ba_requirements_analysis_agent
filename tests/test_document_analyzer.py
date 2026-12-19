
from pathlib import Path

from document_processing.document_analyzer import DocumentAnalyzer


def test_document_analyzer():

    project_root = Path(__file__).resolve().parents[1]

    file_path = (
        project_root
        / "sample_documents"
        / "sample_requirements.pdf"
    )

    analyzer = DocumentAnalyzer()

    results = analyzer.analyze_document(str(file_path))

    print("\nDOCUMENT ANALYSIS RESULTS")
    print("=" * 50)

    for result in results:

        print("\nRequirement:")
        print(result["requirement"])

        print("\nClassification:")
        print(result["analysis"]["classification"])

    assert len(results) == 4

    print("\nDocument analysis integration test passed!")


if __name__ == "__main__":
    test_document_analyzer()
