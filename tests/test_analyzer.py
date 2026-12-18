import json
from unittest.mock import patch

from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils.html import escape
from google.genai import errors

from jobs import analyzer
from jobs.models import Application, Task

URL = reverse("jobs:analyzer")
JD = "We are looking for a Python developer with Django experience."


@override_settings(GEMINI_API_KEY="test-key")
class AnalyzerViewTests(TestCase):
    def test_page_has_text_field_and_button(self):
        """FR09 AC 1, 2: the page has a textarea for the job description and an Analyze button."""
        response = self.client.get(URL)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<textarea name="job_description"')
        self.assertContains(response, "Analyze")

    @patch("jobs.analyzer.analyze")
    def test_empty_field_shows_error_and_makes_no_call(self, mock_analyze):
        """FR09 AC 2: an empty field gives a validation error and does not call the AI."""
        response = self.client.post(URL, {"job_description": "   "})
        self.assertFormError(response.context["form"], "job_description", "This field is required.")
        self.assertContains(response, "Please correct the errors below.")
        mock_analyze.assert_not_called()

    @patch("jobs.analyzer.analyze", side_effect=analyzer.AnalyzerError("The AI analysis failed. Please try again later."))
    def test_ai_error_shows_message_and_keeps_text(self, mock_analyze):
        """FR09 AC 8: an AI failure shows a clear message, and the page stays usable with the text kept."""
        response = self.client.post(URL, {"job_description": JD})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "The AI analysis failed. Please try again later.")
        self.assertContains(response, "alert-danger")
        self.assertContains(response, JD)
        mock_analyze.assert_called_once_with(JD)


@override_settings(GEMINI_API_KEY="")
class NoKeyTests(TestCase):
    """NFR06: without an API key the core app works and the analyzer says the AI is not available."""

    def test_analyzer_shows_not_available(self):
        response = self.client.get(URL)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "AI not available: set GEMINI_API_KEY in .env")
        self.assertContains(response, "<fieldset disabled>")

    @patch("jobs.analyzer.analyze")
    def test_post_makes_no_call(self, mock_analyze):
        response = self.client.post(URL, {"job_description": JD})
        self.assertContains(response, "AI not available")
        mock_analyze.assert_not_called()

    @patch("jobs.analyzer.analyze")
    def test_empty_post_shows_no_field_error(self, mock_analyze):
        response = self.client.post(URL, {"job_description": ""})
        self.assertNotContains(response, "This field is required.")
        mock_analyze.assert_not_called()

    def test_core_pages_return_200(self):
        app = Application.objects.create(
            company_name="Acme GmbH", job_title="Developer", location="Kufstein", application_date="2026-12-01"
        )
        urls = [reverse(f"jobs:{name}") for name in
                ["application_list", "application_create", "task_list", "task_create", "analyzer"]]
        urls += [reverse("jobs:application_update", args=[app.pk]), reverse("jobs:application_delete", args=[app.pk])]
        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)


@override_settings(GEMINI_API_KEY="secret-test-key")
class AnalyzerServiceErrorTests(TestCase):
    """FR09 AC 8: every failure becomes an AnalyzerError with a message that is safe to show."""

    def assert_error(self, message, **patch_kwargs):
        with patch("jobs.analyzer._generate", **patch_kwargs), self.assertLogs("jobs.analyzer") as logs:
            with self.assertRaisesMessage(analyzer.AnalyzerError, message):
                analyzer.analyze(JD)
        self.assertNotIn("secret-test-key", "\n".join(logs.output))

    def test_api_error(self):
        api_error = errors.ServerError(500, {"error": {"code": 500, "message": "boom", "status": "INTERNAL"}})
        self.assert_error("The AI analysis failed. Please try again later.", side_effect=api_error)

    def test_timeout(self):
        self.assert_error(
            "The AI service did not respond in time. Please try again.", side_effect=TimeoutError("timed out")
        )

    def test_broken_json(self):
        self.assert_error("The AI returned an unusable result. Please try again.", return_value="{not json")

    def test_missing_key(self):
        data = json.dumps({"skills": ["Python"], "qualifications": [], "responsibilities": []})
        self.assert_error("The AI returned an unusable result. Please try again.", return_value=data)

    def test_value_not_list_of_strings(self):
        data = json.dumps({"skills": "Python", "qualifications": [], "responsibilities": [], "keywords": []})
        self.assert_error("The AI returned an unusable result. Please try again.", return_value=data)

    def test_all_lists_empty(self):
        data = json.dumps({"skills": [], "qualifications": [], "responsibilities": [], "keywords": []})
        self.assert_error("The AI returned an unusable result. Please try again.", return_value=data)


RESULT = {
    "skills": ["Python", "Django"],
    "qualifications": ["Bachelor's degree in computer science"],
    "responsibilities": ["Build and maintain web applications"],
    "keywords": ["REST", "agile"],
}


@override_settings(GEMINI_API_KEY="test-key")
class AnalyzerResultViewTests(TestCase):
    @patch("jobs.analyzer.analyze", return_value=RESULT)
    def test_four_labelled_sections_shown(self, mock_analyze):
        """FR09 AC 3-7: the result is shown in four labelled sections on the same page."""
        response = self.client.post(URL, {"job_description": JD})
        for heading in ["Technical skills", "Qualifications", "Key responsibilities", "Keywords"]:
            self.assertContains(response, f"<h2 class=\"h5 card-title\">{heading}</h2>", html=True)
        for items in RESULT.values():
            for item in items:
                self.assertContains(response, f"<li>{escape(item)}</li>", html=True)

    @patch("jobs.analyzer.analyze", return_value=RESULT)
    def test_result_not_saved(self, mock_analyze):
        """FR09 AC 7: the analysis is not saved."""
        self.client.post(URL, {"job_description": JD})
        self.assertEqual(Application.objects.count() + Task.objects.count(), 0)

    @patch("jobs.analyzer.analyze", return_value={**RESULT, "keywords": []})
    def test_empty_section_says_none_found(self, mock_analyze):
        """FR09: a section with no items says so instead of being blank."""
        self.assertContains(self.client.post(URL, {"job_description": JD}), "None found.")


@override_settings(GEMINI_API_KEY="secret-test-key", GEMINI_MODEL="test-model", GEMINI_TIMEOUT_MS=1234)
class AnalyzerServiceTests(TestCase):
    def test_valid_json_returns_four_lists(self):
        """FR09 AC 3-6: valid JSON becomes a dict with the four lists, items trimmed and blanks dropped."""
        raw = json.dumps({**RESULT, "keywords": [" REST ", "", "agile"]})
        with patch("jobs.analyzer._generate", return_value=raw):
            self.assertEqual(analyzer.analyze(JD), RESULT)

    def test_prompt_contains_job_description(self):
        """FR09: the job description is sent to the AI inside the prompt."""
        with patch("jobs.analyzer._generate", return_value=json.dumps(RESULT)) as mock_generate:
            analyzer.analyze(JD)
        prompt = mock_generate.call_args.args[0]
        self.assertIn(JD, prompt)
        for key in analyzer.RESULT_KEYS:
            self.assertIn(key, prompt)

    @patch("google.genai.Client")
    def test_generate_calls_sdk_with_settings_and_schema(self, mock_client_cls):
        """FR09: the SDK gets the key, model, timeout (ms) and the JSON schema; no network call is made."""
        client = mock_client_cls.return_value.__enter__.return_value
        client.models.generate_content.return_value.text = json.dumps(RESULT)

        self.assertEqual(analyzer._generate("prompt"), json.dumps(RESULT))

        kwargs = mock_client_cls.call_args.kwargs
        self.assertEqual(kwargs["api_key"], "secret-test-key")
        self.assertEqual(kwargs["http_options"].timeout, 1234)
        call = client.models.generate_content.call_args.kwargs
        self.assertEqual(call["model"], "test-model")
        self.assertEqual(call["contents"], "prompt")
        self.assertEqual(call["config"].response_mime_type, "application/json")
        self.assertEqual(call["config"].response_json_schema, analyzer.SCHEMA)
        self.assertEqual(sorted(analyzer.SCHEMA["required"]), sorted(analyzer.RESULT_KEYS))
