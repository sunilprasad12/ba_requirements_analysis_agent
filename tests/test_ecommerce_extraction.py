
from document_processing.docx_reader import extract_text_from_docx
from document_processing.requirement_extractor import extract_requirements

file_path = (
    "/Users/sunilprasad/Downloads/"
    "BA_Insight_PRD_Test_Pack/01_ecommerce_prd.docx"
)

# Extract raw document text
document_text = extract_text_from_docx(file_path)

print("\nCHECK 1: DOCUMENT TEXT")
print("=" * 50)
print("Total characters:", len(document_text))

# Check whether requirement IDs exist in extracted text
print("\nCHECK 2: REQUIREMENT ID SEARCH")
print("=" * 50)

for requirement_id in ["REQ-EC-001", "REQ-EC-002", "REQ-EC-003"]:
    print(requirement_id, "FOUND:", requirement_id in document_text)

# Display the actual requirement table rows
print("\nCHECK 3: REQUIREMENT TABLE")
print("=" * 50)

for line in document_text.splitlines():
    if "REQ-" in line:
        print(line)

# Run the requirement extractor
requirements = extract_requirements(document_text)

print("\nCHECK 4: EXTRACTION RESULT")
print("=" * 50)
print("Total requirements:", len(requirements))

for requirement in requirements:
    print(requirement)
