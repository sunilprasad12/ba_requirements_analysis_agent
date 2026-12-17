
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


class RequirementFinding(BaseModel):

    model_config = ConfigDict(extra="forbid")

    category: Literal[
        "ambiguity",
        "missing_information",
        "not_testable",
        "non_atomic",
        "other"
    ]

    severity: Literal["low", "medium", "high"]

    evidence: str

    explanation: str

    recommendation: str


class RequirementAnalysis(BaseModel):

    model_config = ConfigDict(extra="forbid")

    original_requirement: str

    classification: Literal[
        "functional",
        "non_functional",
        "mixed",
        "unclear"
    ]

    summary: str

    findings: list[RequirementFinding] = Field(
        default_factory=list
    )

    clarification_questions: list[str] = Field(
        default_factory=list
    )

    suggested_rewrite: str | None = None

    assumptions: list[str] = Field(
        default_factory=list
    )
