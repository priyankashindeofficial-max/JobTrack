import json
from unittest.mock import patch

from django.test import TestCase, override_settings
from django.urls import reverse
from google.genai import errors

from jobs import analyzer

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

    def test_core_pages_return_200(self):
        for name in ["application_list", "application_create", "task_list", "task_create", "analyzer"]:
            with self.subTest(page=name):
                self.assertEqual(self.client.get(reverse(f"jobs:{name}")).status_code, 200)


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
