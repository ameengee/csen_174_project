import asyncio
import json
from typing import Any, TypeVar

import google.generativeai as genai
import structlog
from pydantic import BaseModel

from backend.configs.exceptions import UpstreamError
from backend.configs.settings import get_settings

log = structlog.get_logger(__name__)

T = TypeVar("T", bound=BaseModel)


async def gemini_json(schema: type[T], system: str, parts: list[Any], error: str) -> T:
    """Ask Gemini for JSON matching `schema` and parse it. Any failure raises UpstreamError(error)."""
    settings = get_settings()
    if not settings.gemini_api_key:
        raise UpstreamError("GEMINI_API_KEY is not set.")
    genai.configure(api_key=settings.gemini_api_key)
    model = genai.GenerativeModel(settings.gemini_model, system_instruction=system)
    prompt = [
        *parts,
        "Return ONLY valid JSON matching this JSON schema "
        "(use null for unknown nullable fields and [] for empty lists):\n"
        + json.dumps(schema.model_json_schema()),
    ]
    try:
        response = await asyncio.to_thread(
            model.generate_content,
            prompt,
            generation_config={"response_mime_type": "application/json"},
        )
        text = (response.text or "").strip()
        if text.startswith("```"):
            text = text.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
        return schema.model_validate_json(text)
    except Exception as e:
        log.error("gemini_error", schema=schema.__name__, error_type=type(e).__name__, error=str(e))
        raise UpstreamError(error) from e
