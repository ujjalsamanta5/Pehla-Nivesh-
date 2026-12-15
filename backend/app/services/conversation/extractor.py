"""Understands free text. LLM when enabled, otherwise deterministic fallback."""
from app.core.config import settings
from .fallback_parser import parse_text

def extract_facts(text: str, lang: str = "en") -> dict:
    if settings.llm_enabled:
        from .llm_client import llm_extract
        return llm_extract(text, lang)
    return parse_text(text)
