from typing import List, Literal
from pydantic import BaseModel, Field, field_validator


class AskRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=1000,
        description="The question to send to the AI model",
    )

    @field_validator("question")
    @classmethod
    def question_must_not_be_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Question must not be blank")

        return value.strip()


class AskResponse(BaseModel):
    answer: str


class TriageTicketRequest(BaseModel):
    message: str = Field(..., min_length=10)
    product_area: str = Field(..., min_length=2)
    user_type: Literal["CUSTOMER", "INTERNAL_USER", "DEVELOPER", "MANAGER"]
    urgency_hint: str | None = None


class TriageTicketResponse(BaseModel):
    category: Literal[
        "BUG",
        "FEATURE_REQUEST",
        "QUESTION",
        "INCIDENT",
        "TASK",
        "OTHER",
    ]
    priority: Literal["LOW", "MEDIUM", "HIGH", "CRITICAL"]
    summary: str
    probable_cause: str
    suggested_team: Literal[
        "Frontend",
        "Backend",
        "DevOps",
        "QA",
        "Product",
        "Support",
        "Unknown",
    ]
    required_information: List[str]
    suggested_next_steps: List[str]
    customer_reply: str
