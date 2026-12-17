
import os

import ollama
from dotenv import load_dotenv
from pydantic import ValidationError

from agents.prompts import SYSTEM_PROMPT
from models.requirements import RequirementAnalysis


load_dotenv()


class RequirementsAnalysisAgent:

    def __init__(self, model: str | None = None):

        self.model = (
            model
            or os.getenv("OLLAMA_MODEL")
            or "qwen3:0.6b"
        )

    def analyze_requirement(
        self,
        requirement_text: str
    ) -> RequirementAnalysis:

        # Step 1: Validate input
        if not requirement_text.strip():
            raise ValueError(
                "Requirement text cannot be empty."
            )

        # Step 2: Generate JSON schema from Pydantic
        schema = RequirementAnalysis.model_json_schema()

        # Step 3: Communicate with Ollama
        try:

            response = ollama.chat(
                model=self.model,

                messages=[
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    },
                    {
                        "role": "user",
                        "content": (
                            "Analyse this business requirement:\n\n"
                            f"{requirement_text}"
                        )
                    }
                ],

                # Important change: pass the actual JSON schema
                format=schema,

                options={
                    "temperature": 0
                }
            )

        except Exception as error:

            raise RuntimeError(
                f"Ollama communication failed: {error}"
            ) from error

        # Step 4: Extract AI response
        raw_response = response.message.content

        # Step 5: Validate response using Pydantic
        try:

            analysis = RequirementAnalysis.model_validate_json(
                raw_response
            )

        except ValidationError as error:

            raise ValueError(
                "The AI response did not match the "
                f"expected structure.\n\n"
                f"Validation details: {error}\n\n"
                f"Raw response: {raw_response}"
            ) from error

        # Step 6: Return validated result
        return analysis
