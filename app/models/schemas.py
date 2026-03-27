from typing import Literal, Optional
from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    instruction: str = Field(..., min_length=3, max_length=600)
    family: Literal["ip", "ip6", "inet"] = "inet"
    table: str = Field(default="filter", min_length=1, max_length=32)
    chain: str = Field(default="input", min_length=1, max_length=32)


class ExplainRequest(BaseModel):
    rule: str = Field(..., min_length=3, max_length=600)


class RuleResponse(BaseModel):
    rule: str
    explanation: str
    warnings: list[str] = []
    validated: bool = False
    validation_message: Optional[str] = None


class HealthResponse(BaseModel):
    status: str
    app: str
