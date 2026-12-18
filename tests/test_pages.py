from datetime import date

from django.contrib.messages import ERROR, SUCCESS
from django.contrib.messages.storage.fallback import FallbackStorage
from django.template.loader import render_to_string
from django.test import RequestFactory, TestCase
from django.urls import reverse
from django.utils import timezone

from jobs.models import Application


class HomePageTests(TestCase):
    def setUp(self):
        self.response = self.client.get(reverse("jobs:application_list"))

    def test_home_url_is_root(self):
        """NFR01: the app opens at the site root."""
        self.assertEqual(reverse("jobs:application_list"), "/")

    def test_home_returns_200(self):
        """NFR01: the home page loads."""
        self.assertEqual(self.response.status_code, 200)

    def test_home_uses_base_layout(self):
        """NFR02: the home page extends the shared Bootstrap base template."""
        self.assertTemplateUsed(self.response, "jobs/application_list.html")
        self.assertTemplateUsed(self.response, "jobs/base.html")

    def test_navbar_has_applications_link(self):
        """NFR02: the navigation bar links to Applications."""
        self.assertContains(self.response, '<nav class="navbar')
        self.assertContains(
            self.response,
            '<a class="nav-link active" aria-current="page" href="/">Applications</a>',
            html=True,
        )

    def test_bootstrap_loaded(self):
        """NFR02: Bootstrap 5.3.9 is loaded from jsDelivr."""
        self.assertContains(
            self.response,
            "https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css",
        )
        self.assertContains(
            self.response,
            "https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.min.js",
        )


class MessagesAreaTests(TestCase):
    def render_with_message(self, level, text):
        request = RequestFactory().get("/")
        request.session = {}
        storage = FallbackStorage(request)
        storage.add(level, text)
        request._messages = storage
        return render_to_string("jobs/base.html", request=request)

    def test_success_message_rendered(self):
        """NFR05: success messages appear as a green alert in the base layout."""
        html = self.render_with_message(SUCCESS, "Saved!")
        self.assertIn("alert-success", html)
        self.assertIn("Saved!", html)

    def test_error_message_rendered_as_danger(self):
        """NFR05: error messages appear as a red (danger) alert."""
        html = self.render_with_message(ERROR, "Something went wrong.")
        self.assertIn("alert-danger", html)
        self.assertIn("Something went wrong.", html)


class NavigationTests(TestCase):
    def test_navbar_has_tasks_link(self):
        """NFR02: the navigation bar links to Tasks."""
        response = self.client.get("/")
        self.assertContains(response, f'href="{reverse("jobs:task_list")}">Tasks</a>')


class CorePagesTests(TestCase):
    """NFR02, NFR05: every core page loads, shares the layout and is one click from the navigation bar."""

    def setUp(self):
        app = Application.objects.create(
            company_name="Acme GmbH", job_title="Developer", location="Kufstein", application_date=timezone.localdate()
        )
        self.urls = [
            reverse("jobs:application_list"),
            reverse("jobs:application_create"),
            reverse("jobs:application_update", args=[app.pk]),
            reverse("jobs:application_delete", args=[app.pk]),
            reverse("jobs:task_list"),
            reverse("jobs:task_create"),
            reverse("jobs:analyzer"),
        ]

    def test_every_core_page_returns_200_with_navigation(self):
        for url in self.urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, "jobs/base.html")
                self.assertContains(response, f'href="{reverse("jobs:application_list")}">Applications</a>')
                self.assertContains(response, f'href="{reverse("jobs:task_list")}">Tasks</a>')
                self.assertContains(response, f'href="{reverse("jobs:analyzer")}">Analyzer</a>')

    def test_every_page_has_one_heading(self):
        for url in self.urls:
            with self.subTest(url=url):
                self.assertContains(self.client.get(url), "<h1", count=1)


class FormErrorMessageTests(TestCase):
    """NFR05: an invalid form shows a clear error banner as well as the field errors."""

    def test_application_form_error_banner(self):
        response = self.client.post(reverse("jobs:application_create"), {})
        self.assertContains(response, "alert-danger")
        self.assertContains(response, "Please correct the errors below.")

    def test_task_form_error_banner(self):
        Application.objects.create(
            company_name="Acme GmbH", job_title="Developer", location="Kufstein", application_date=timezone.localdate()
        )
        response = self.client.post(reverse("jobs:task_create"), {})
        self.assertContains(response, "Please correct the errors below.")
