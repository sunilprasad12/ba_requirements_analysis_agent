
from pathlib import Path
from typing import Callable

from document_processing.pdf_reader import extract_text_from_pdf
from document_processing.docx_reader import extract_text_from_docx
from document_processing.requirement_extractor import extract_requirements
from agents.requirements_agent import RequirementsAnalysisAgent


class DocumentAnalyzer:

    def __init__(self):
        self.agent = RequirementsAnalysisAgent()

    def analyze_document(
        self,
        file_path: str,
        progress_callback: Callable | None = None
    ):

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Document not found: {file_path}"
            )

        extension = path.suffix.lower()

        # Step 1: Extract document text
        if extension == ".pdf":
            document_text = extract_text_from_pdf(str(path))

        elif extension == ".docx":
            document_text = extract_text_from_docx(str(path))

        else:
            raise ValueError(
                "Unsupported document format. Use PDF or DOCX."
            )

        # Step 2: Extract requirements
        requirements = extract_requirements(document_text)

        if not requirements:
            raise ValueError(
                "No requirements found in the document."
            )

        # Step 3: Analyse each requirement
        analysis_results = []

        total = len(requirements)

        for index, requirement in enumerate(requirements, start=1):

            analysis = self.agent.analyze_requirement(requirement)

            analysis_results.append({
                "requirement": requirement,
                "analysis": analysis.model_dump()
            })

            # Update progress after each successful analysis
            if progress_callback:
                progress_callback(
                    index,
                    total,
                    requirement
                )

        return analysis_results
