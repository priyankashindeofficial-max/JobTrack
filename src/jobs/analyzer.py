"""The only module that talks to the Gemini API, so the rest of the app never depends on it."""

import json
import logging

from django.conf import settings

logger = logging.getLogger(__name__)

RESULT_KEYS = ("skills", "qualifications", "responsibilities", "keywords")

MSG_API_ERROR = "The AI analysis failed. Please try again later."
MSG_TIMEOUT = "The AI service did not respond in time. Please try again."
MSG_UNUSABLE = "The AI returned an unusable result. Please try again."


class AnalyzerError(Exception):
    """Raised for any analysis failure; the message is safe to show to the user."""


def is_available():
    return bool(settings.GEMINI_API_KEY)


def analyze(text):
    try:
        raw = _generate(_build_prompt(text))
    except Exception as exc:
        logger.exception("Gemini call failed")
        raise AnalyzerError(MSG_API_ERROR if _is_api_error(exc) else MSG_TIMEOUT) from exc
    return _parse(raw)


def _build_prompt(text):
    return text


def _generate(prompt):
    raise NotImplementedError


def _is_api_error(exc):
    try:
        from google.genai import errors
    except ImportError:
        return False
    return isinstance(exc, errors.APIError)


def _parse(raw):
    try:
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise ValueError("result is not an object")
        result = {}
        for key in RESULT_KEYS:
            items = data[key]
            if not isinstance(items, list) or not all(isinstance(item, str) for item in items):
                raise ValueError(f"{key} is not a list of strings")
            result[key] = [item.strip() for item in items if item.strip()]
        if not any(result.values()):
            raise ValueError("all lists are empty")
    except (TypeError, ValueError, KeyError):
        logger.exception("Unusable Gemini output")
        raise AnalyzerError(MSG_UNUSABLE) from None
    return result
