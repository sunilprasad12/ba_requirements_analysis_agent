
from document_processing.docx_reader import extract_text_from_docx

file_path = "sample_documents/01_ecommerce_prd.docx"

text = extract_text_from_docx("/Users/sunilprasad/Downloads/"
    "BA_Insight_PRD_Test_Pack/01_ecommerce_prd.docx")

print("EXTRACTED DOCX CONTENT")
print("=" * 60)

print(text)

print("\nTOTAL EXTRACTED CHARACTERS:", len(text))
