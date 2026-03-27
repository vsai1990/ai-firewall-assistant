import json
from typing import Any, Dict

from openai import OpenAI

from app.core.config import get_settings
from app.services.prompting import (
    SYSTEM_PROMPT,
    build_explainer_prompt,
    build_generation_prompt,
)


class LLMService:
    def __init__(self) -> None:
        settings = get_settings()
        self.model = settings.openai_model
        self.client = OpenAI(api_key=settings.openai_api_key) if settings.openai_api_key else None

    def _extract_json(self, text: str) -> Dict[str, Any]:
        text = text.strip()
        if text.startswith("```"):
            text = text.strip("`")
            text = text.replace("json", "", 1).strip()
        return json.loads(text)

    def _run(self, prompt: str) -> Dict[str, Any]:
        if not self.client:
            raise RuntimeError("OPENAI_API_KEY is not configured.")

        response = self.client.responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )
        return self._extract_json(response.output_text)

    def generate_rule(self, instruction: str, family: str, table: str, chain: str) -> Dict[str, Any]:
        prompt = build_generation_prompt(instruction, family, table, chain)
        return self._run(prompt)

    def explain_rule(self, rule: str) -> Dict[str, Any]:
        prompt = build_explainer_prompt(rule)
        data = self._run(prompt)
        return {
            "rule": rule,
            "explanation": data.get("explanation", "No explanation returned."),
            "warnings": data.get("warnings", []),
        }
