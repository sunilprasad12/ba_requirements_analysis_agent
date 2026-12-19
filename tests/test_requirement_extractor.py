
from document_processing.requirement_extractor import (
    extract_requirements
)


def test_requirement_extraction():

    document_text = """
    Sample Business Requirements

    REQ-001: The system shall allow users to register
    using their email address.

    REQ-002: The system shall allow users to reset
    their passwords.

    REQ-003: The application must display search results
    within 2 seconds.

    REQ-004: Users shall receive an email confirmation
    after successful registration.
    """

    requirements = extract_requirements(document_text)

    print("\nEXTRACTED REQUIREMENTS")
    print("=" * 40)

    for requirement in requirements:
        print(requirement)

    # Validate the number of requirements
    assert len(requirements) == 4

    # Validate requirement IDs
    assert "REQ-001" in requirements[0]
    assert "REQ-002" in requirements[1]
    assert "REQ-003" in requirements[2]
    assert "REQ-004" in requirements[3]

    print("\nRequirement extraction test passed!")


def test_empty_document():

    requirements = extract_requirements("")

    assert requirements == []

    print("Empty document test passed!")


if __name__ == "__main__":
    test_requirement_extraction()
    test_empty_document()
