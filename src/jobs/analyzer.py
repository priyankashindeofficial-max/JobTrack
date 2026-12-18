"""The only module that talks to the Gemini API, so the rest of the app never depends on it."""

import json
import logging

from django.conf import settings

logger = logging.getLogger(__name__)

RESULT_KEYS = ("skills", "qualifications", "responsibilities", "keywords")

SCHEMA = {
    "type": "object",
    "properties": {key: {"type": "array", "items": {"type": "string"}} for key in RESULT_KEYS},
    "required": list(RESULT_KEYS),
}

PROMPT = """You help a job seeker tailor their CV and cover letter.
Read the job description below and extract:
- skills: the required technical skills (tools, languages, technologies)
- qualifications: the required qualifications (degrees, certificates, years of experience, languages)
- responsibilities: the key responsibilities of the role, each as one short sentence
- keywords: other important keywords a CV should mention
Use only information from the job description. Use an empty list when a category is not mentioned.

<job_description>
{text}
</job_description>
"""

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
    return PROMPT.format(text=text)


def _generate(prompt):
    # Imported here so the app still starts when the package is missing.
    from google import genai
    from google.genai import types

    with genai.Client(
        api_key=settings.GEMINI_API_KEY,
        http_options=types.HttpOptions(timeout=settings.GEMINI_TIMEOUT_MS),
    ) as client:
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_json_schema=SCHEMA,
            ),
        )
    return response.text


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
