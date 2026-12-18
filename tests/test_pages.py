from django.contrib.messages import ERROR, SUCCESS
from django.contrib.messages.storage.fallback import FallbackStorage
from django.template.loader import render_to_string
from django.test import RequestFactory, TestCase
from django.urls import reverse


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
