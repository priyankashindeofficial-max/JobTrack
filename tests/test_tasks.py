from datetime import date

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from jobs.models import Application, Task


def make_app(company="Acme GmbH"):
    return Application.objects.create(
        company_name=company, job_title="Junior Developer", location="Kufstein", application_date=timezone.localdate()
    )


class TaskCreateTests(TestCase):
    url = reverse("jobs:task_create")

    def test_valid_task_saved_and_listed(self):
        """FR03: a task with a title and an application is saved and listed."""
        app = make_app()
        response = self.client.post(self.url, {"title": "Send portfolio", "application": app.pk}, follow=True)
        self.assertRedirects(response, reverse("jobs:task_list"))
        task = Task.objects.get()
        self.assertEqual((task.title, task.application, task.done), ("Send portfolio", app, False))
        self.assertContains(response, "Send portfolio")
        self.assertContains(response, "Task &quot;Send portfolio&quot; added.")

    def test_no_applications_shows_message_and_no_form(self):
        """FR03: with no applications, show "Add an application first" with a link, and no form."""
        response = self.client.get(self.url)
        self.assertContains(response, "Add an application first")
        self.assertContains(response, f'href="{reverse("jobs:application_create")}"')
        self.assertNotContains(response, 'name="title"')

    def test_no_applications_post_saves_nothing(self):
        """FR03: with no applications, a POST cannot save a task."""
        response = self.client.post(self.url, {"title": "Send portfolio", "application": ""})
        self.assertEqual(Task.objects.count(), 0)
        self.assertContains(response, "Add an application first")

    def test_missing_title_rejected(self):
        """FR03, NFR04: a missing title gives an error and saves nothing."""
        app = make_app()
        response = self.client.post(self.url, {"title": "", "application": app.pk})
        self.assertFormError(response.context["form"], "title", "This field is required.")
        self.assertEqual(Task.objects.count(), 0)

    def test_missing_application_rejected(self):
        """FR03, NFR04: a missing application gives an error and saves nothing."""
        make_app()
        response = self.client.post(self.url, {"title": "Send portfolio", "application": ""})
        self.assertFormError(response.context["form"], "application", "This field is required.")
        self.assertEqual(Task.objects.count(), 0)

    def test_application_dropdown_lists_applications(self):
        """FR03: the application is chosen from a dropdown of existing applications."""
        make_app("Acme GmbH")
        make_app("Beta AG")
        response = self.client.get(self.url)
        self.assertContains(response, '<select name="application"')
        self.assertContains(response, "Acme GmbH")
        self.assertContains(response, "Beta AG")


class TaskListTests(TestCase):
    url = reverse("jobs:task_list")

    def test_list_shows_title_company_and_checkbox(self):
        """FR03: each task shows its title, linked company and a Done checkbox."""
        Task.objects.create(title="Send portfolio", application=make_app("Acme GmbH"))
        response = self.client.get(self.url)
        self.assertContains(response, "Send portfolio")
        self.assertContains(response, "Acme GmbH")
        self.assertContains(response, 'type="checkbox"')

    def test_empty_state(self):
        """NFR05: with no tasks, the list says so and links to the task form."""
        response = self.client.get(self.url)
        self.assertContains(response, "No tasks yet")
        self.assertContains(response, f'href="{reverse("jobs:task_create")}"')


class TaskToggleTests(TestCase):
    def setUp(self):
        self.task = Task.objects.create(title="Send portfolio", application=make_app())
        self.url = reverse("jobs:task_toggle", args=[self.task.pk])

    def test_tick_marks_done(self):
        """FR03: ticking Done saves the task as done and shows it as done."""
        response = self.client.post(self.url, {"done": "on"}, follow=True)
        self.assertRedirects(response, reverse("jobs:task_list"))
        self.task.refresh_from_db()
        self.assertTrue(self.task.done)
        self.assertContains(response, "checked")

    def test_untick_marks_not_done(self):
        """FR03: unticking Done saves the task as not done."""
        self.task.done = True
        self.task.save()
        self.client.post(self.url, {})
        self.task.refresh_from_db()
        self.assertFalse(self.task.done)

    def test_get_changes_nothing(self):
        """FR03: a GET to the toggle URL never changes data."""
        response = self.client.get(self.url, {"done": "on"})
        self.assertEqual(response.status_code, 405)
        self.task.refresh_from_db()
        self.assertFalse(self.task.done)

    def test_unknown_task_404(self):
        """FR03: an unknown task id returns 404."""
        response = self.client.post(reverse("jobs:task_toggle", args=[9999]), {"done": "on"})
        self.assertEqual(response.status_code, 404)
