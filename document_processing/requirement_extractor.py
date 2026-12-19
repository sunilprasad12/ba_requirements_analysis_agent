
import re


def extract_requirements(document_text: str) -> list[str]:
    """
    Extract individual requirements using requirement IDs.

    Supported formats:
    REQ-001
    REQ-EC-001
    FR-001
    FR-EC-001
    NFR-001
    NFR-SEC-001
    """

    if not document_text or not document_text.strip():
        return []

    # Recognise standard and extended requirement IDs
    pattern = re.compile(
        r"\b(?:REQ|FR|NFR)(?:-[A-Z]{2,})?-\d+\b",
        re.IGNORECASE
    )

    matches = list(pattern.finditer(document_text))

    requirements = []

    # Extract each requirement separately
    for index, match in enumerate(matches):

        start = match.start()

        if index + 1 < len(matches):
            end = matches[index + 1].start()
        else:
            end = len(document_text)

        requirement_block = document_text[start:end].strip()

        # Handle table-based requirements
        if "|" in requirement_block:

            columns = [
                column.strip()
                for column in requirement_block.split("|")
            ]

            if len(columns) >= 3:
                requirement_id = columns[0]
                requirement_statement = columns[2]

                requirement = (
                    f"{requirement_id}: "
                    f"{requirement_statement}"
                )
            else:
                requirement = requirement_block

        else:
            # Handle paragraph-based requirements
            requirement = requirement_block

        # Clean whitespace
        requirement = re.sub(
            r"\s+",
            " ",
            requirement
        ).strip()

        if requirement:
            requirements.append(requirement)

    return requirements
