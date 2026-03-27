from fastapi import APIRouter, HTTPException

from app.core.config import get_settings
from app.models.schemas import ExplainRequest, HealthResponse, GenerateRequest, RuleResponse
from app.services.openai_client import LLMService
from app.services.validator import validate_rule

router = APIRouter()
service = LLMService()


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    settings = get_settings()
    return HealthResponse(status="ok", app=settings.app_name)


@router.post("/generate", response_model=RuleResponse)
def generate_rule(payload: GenerateRequest) -> RuleResponse:
    try:
        result = service.generate_rule(
            instruction=payload.instruction,
            family=payload.family,
            table=payload.table,
            chain=payload.chain,
        )
        rule = result["rule"]
        validated, message = validate_rule(rule)
        return RuleResponse(
            rule=rule,
            explanation=result.get("explanation", ""),
            warnings=result.get("warnings", []),
            validated=validated,
            validation_message=message,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.post("/explain", response_model=RuleResponse)
def explain_rule(payload: ExplainRequest) -> RuleResponse:
    try:
        validated, message = validate_rule(payload.rule)
        result = service.explain_rule(payload.rule)
        return RuleResponse(
            rule=result["rule"],
            explanation=result["explanation"],
            warnings=result.get("warnings", []),
            validated=validated,
            validation_message=message,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
