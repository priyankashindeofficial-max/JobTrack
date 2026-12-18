from datetime import date, timedelta
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from jobs.models import Application, Task


def valid_data(**overrides):
    data = {
        "company_name": "Acme GmbH",
        "job_title": "Junior Developer",
        "location": "Kufstein",
        "application_date": timezone.localdate().isoformat(),
        "status": "applied",
        "notes": "Referred by a friend",
    }
    data.update(overrides)
    return data


class AddApplicationTests(TestCase):
    url = reverse("jobs:application_create")

    def test_form_page_loads(self):
        """FR01: the add form is reachable."""
        self.assertEqual(self.client.get(self.url).status_code, 200)

    def test_valid_post_saves_redirects_and_shows_message(self):
        """FR01, FR04: a valid form is saved, redirects to the list and shows a success message."""
        response = self.client.post(self.url, valid_data(), follow=True)
        self.assertEqual(Application.objects.count(), 1)
        self.assertRedirects(response, reverse("jobs:application_list"))
        self.assertContains(response, "Application for Junior Developer at Acme GmbH added.")

    def test_each_required_field_empty_is_rejected(self):
        """FR01, NFR04: each required field left empty gives an error and saves nothing."""
        for field in ["company_name", "job_title", "location", "application_date", "status"]:
            with self.subTest(field=field):
                response = self.client.post(self.url, valid_data(**{field: ""}))
                self.assertEqual(response.status_code, 200)
                self.assertFormError(response.context["form"], field, "This field is required.")
                self.assertEqual(Application.objects.count(), 0)

    def test_input_kept_on_error(self):
        """FR01: the user's other input is kept when the form has an error."""
        response = self.client.post(self.url, valid_data(company_name=""))
        self.assertContains(response, 'value="Junior Developer"')
        self.assertContains(response, 'value="Kufstein"')

    def test_future_date_rejected(self):
        """FR01, NFR04: an application date in the future is rejected."""
        tomorrow = (timezone.localdate() + timedelta(days=1)).isoformat()
        response = self.client.post(self.url, valid_data(application_date=tomorrow))
        self.assertFormError(
            response.context["form"], "application_date", "The application date cannot be in the future."
        )
        self.assertEqual(Application.objects.count(), 0)

    def test_future_check_uses_local_date(self):
        """FR01, NFR04: "today" is the local date (Europe/Vienna), not the server's UTC date."""
        with patch("jobs.models.timezone.localdate", return_value=date(2026, 1, 1)):
            response = self.client.post(self.url, valid_data(application_date="2026-01-02"))
        self.assertFormError(
            response.context["form"], "application_date", "The application date cannot be in the future."
        )

    def test_today_is_accepted(self):
        """FR01: today's date is valid."""
        self.client.post(self.url, valid_data())
        self.assertEqual(Application.objects.get().application_date, timezone.localdate())

    def test_notes_optional(self):
        """FR01: notes may be left empty."""
        self.client.post(self.url, valid_data(notes=""))
        self.assertEqual(Application.objects.count(), 1)

    def test_status_offers_five_choices_with_applied_preselected(self):
        """FR01: exactly the five statuses are offered, and Applied is preselected."""
        form = self.client.get(self.url).context["form"]
        self.assertEqual(
            [label for value, label in form.fields["status"].choices],
            ["Applied", "Interview", "Offer Received", "Rejected", "Withdrawn"],
        )
        self.assertEqual(form["status"].value(), "applied")

    def test_date_defaults_to_today(self):
        """FR01: the application date defaults to today."""
        form = self.client.get(self.url).context["form"]
        self.assertEqual(form["application_date"].value(), timezone.localdate())


def make_app(**overrides):
    fields = {
        "company_name": "Acme GmbH",
        "job_title": "Junior Developer",
        "location": "Kufstein",
        "application_date": timezone.localdate(),
        "status": Application.Status.APPLIED,
    }
    fields.update(overrides)
    return Application.objects.create(**fields)


class ApplicationListTests(TestCase):
    url = reverse("jobs:application_list")

    def test_table_shows_all_columns(self):
        """FR02: the table shows company, job title, location, date and status."""
        make_app(status=Application.Status.INTERVIEW, application_date=date(2026, 12, 1))
        response = self.client.get(self.url)
        for text in ["Company", "Job title", "Location", "Application date", "Status",
                     "Acme GmbH", "Junior Developer", "Kufstein", "01.12.2026", "Interview"]:
            self.assertContains(response, text)

    def test_newest_date_first_and_ties_by_id(self):
        """FR02: sorted with the newest application date first; equal dates newest-created first."""
        old = make_app(company_name="Old", application_date=date(2026, 11, 1))
        tie_a = make_app(company_name="TieA", application_date=date(2026, 12, 1))
        tie_b = make_app(company_name="TieB", application_date=date(2026, 12, 1))
        listed = list(self.client.get(self.url).context["applications"])
        self.assertEqual(listed, [tie_b, tie_a, old])

    def test_empty_state(self):
        """FR02: with no applications, show "No applications yet" and a link to add one."""
        response = self.client.get(self.url)
        self.assertContains(response, "No applications yet")
        self.assertContains(response, f'href="{reverse("jobs:application_create")}"')

    def test_home_shows_all_saved_applications(self):
        """FR05: the home URL lists every saved application with no extra action."""
        for i in range(3):
            make_app(company_name=f"Company {i}")
        response = self.client.get("/")
        self.assertEqual(len(response.context["applications"]), 3)
        for i in range(3):
            self.assertContains(response, f"Company {i}")

    def test_added_application_appears_in_list(self):
        """FR01 (list part): after adding, the new application is in the list with the success message."""
        response = self.client.post(reverse("jobs:application_create"), valid_data(), follow=True)
        self.assertContains(response, "added.")
        self.assertContains(response, "<td>Acme GmbH</td>", html=True)


class StatusFilterTests(TestCase):
    url = reverse("jobs:application_list")

    def setUp(self):
        for status in Application.Status:
            make_app(company_name=f"Company {status.label}", status=status)

    def test_filter_offers_all_plus_five_statuses(self):
        """FR08: the filter offers "All" plus the five statuses."""
        response = self.client.get(self.url)
        self.assertContains(response, '<option value="">All</option>', html=True)
        for status in Application.Status:
            self.assertContains(response, f'<option value="{status.value}">{status.label}</option>', html=True)

    def test_each_status_filters(self):
        """FR08: choosing a status shows only applications with that status."""
        for status in Application.Status:
            with self.subTest(status=status.value):
                listed = self.client.get(self.url, {"status": status.value}).context["applications"]
                self.assertEqual([a.status for a in listed], [status.value])

    def test_all_shows_everything(self):
        """FR08: choosing "All" shows every application."""
        response = self.client.get(self.url, {"status": ""})
        self.assertEqual(len(response.context["applications"]), 5)

    def test_unknown_value_shows_everything(self):
        """FR08: an unknown status value is treated as All."""
        response = self.client.get(self.url, {"status": "bogus"})
        self.assertEqual(len(response.context["applications"]), 5)

    def test_selected_status_stays_selected(self):
        """FR08: the chosen status stays selected after filtering."""
        response = self.client.get(self.url, {"status": "interview"})
        self.assertContains(response, '<option value="interview" selected>Interview</option>', html=True)

    def test_no_match_message(self):
        """FR08: when nothing matches, "No applications with this status" is shown."""
        Application.objects.filter(status=Application.Status.OFFER).delete()
        response = self.client.get(self.url, {"status": "offer"})
        self.assertContains(response, "No applications with this status")
        self.assertNotContains(response, "No applications yet")


class EditApplicationTests(TestCase):
    def setUp(self):
        self.app = make_app(application_date=date(2026, 12, 1))
        self.url = reverse("jobs:application_update", args=[self.app.pk])

    def test_form_prefilled(self):
        """FR06: the edit form is pre-filled with the current values."""
        response = self.client.get(self.url)
        self.assertContains(response, 'value="Acme GmbH"')
        self.assertContains(response, 'value="2026-12-01"')
        self.assertEqual(response.context["form"].instance, self.app)

    def test_valid_change_saved_and_shown(self):
        """FR06: valid changes are stored and shown in the list with a success message."""
        data = valid_data(application_date="2026-12-01", status="interview")
        response = self.client.post(self.url, data, follow=True)
        self.assertRedirects(response, reverse("jobs:application_list"))
        self.app.refresh_from_db()
        self.assertEqual(self.app.status, "interview")
        self.assertContains(response, "Application for Junior Developer at Acme GmbH updated.")
        self.assertContains(response, "<td>Interview</td>", html=True)

    def test_empty_required_field_rejected_and_unchanged(self):
        """FR06, NFR04: an empty required field is rejected and the stored record is unchanged."""
        response = self.client.post(self.url, valid_data(company_name="", application_date="2026-12-01"))
        self.assertFormError(response.context["form"], "company_name", "This field is required.")
        self.app.refresh_from_db()
        self.assertEqual(self.app.company_name, "Acme GmbH")

    def test_future_date_rejected_and_unchanged(self):
        """FR06, NFR04: a future date is rejected (same rule as FR01) and the record is unchanged."""
        tomorrow = (timezone.localdate() + timedelta(days=1)).isoformat()
        response = self.client.post(self.url, valid_data(application_date=tomorrow))
        self.assertFormError(
            response.context["form"], "application_date", "The application date cannot be in the future."
        )
        self.app.refresh_from_db()
        self.assertEqual(self.app.application_date, date(2026, 12, 1))

    def test_unknown_id_404(self):
        """FR06: an unknown application id returns 404."""
        self.assertEqual(self.client.get(reverse("jobs:application_update", args=[9999])).status_code, 404)

    def test_list_has_edit_link(self):
        """FR06: each row of the list links to its edit form."""
        self.assertContains(self.client.get("/"), f'href="{self.url}"')


class DeleteApplicationTests(TestCase):
    def setUp(self):
        self.app = make_app()
        self.url = reverse("jobs:application_delete", args=[self.app.pk])

    def add_tasks(self, n):
        for i in range(n):
            Task.objects.create(title=f"Task {i}", application=self.app)

    def test_get_shows_confirmation_and_deletes_nothing(self):
        """FR07: choosing delete shows a confirmation page; nothing is deleted yet."""
        response = self.client.get(self.url)
        self.assertContains(response, "Delete application")
        self.assertContains(response, "Acme GmbH")
        self.assertTrue(Application.objects.filter(pk=self.app.pk).exists())

    def test_warning_with_task_count(self):
        """FR07: with N tasks, the confirmation says "This will also delete N related task(s).\""""
        self.add_tasks(2)
        response = self.client.get(self.url)
        self.assertContains(response, "This will also delete 2 related task(s).")
        self.assertEqual(response.context["task_count"], 2)

    def test_no_warning_without_tasks(self):
        """FR07: with no tasks, no task warning is shown."""
        self.assertNotContains(self.client.get(self.url), "related task(s)")

    def test_post_deletes_application_and_tasks(self):
        """FR07: confirming deletes the application and all its tasks, with a success message."""
        self.add_tasks(2)
        response = self.client.post(self.url, follow=True)
        self.assertRedirects(response, reverse("jobs:application_list"))
        self.assertEqual(Application.objects.count(), 0)
        self.assertEqual(Task.objects.count(), 0)
        self.assertContains(response, "Application for Junior Developer at Acme GmbH deleted.")

    def test_cancel_is_a_link_back_to_list(self):
        """FR07: cancel is a plain link to the list, so it cannot delete anything."""
        response = self.client.get(self.url)
        self.assertContains(response, f'<a href="{reverse("jobs:application_list")}" class="btn btn-outline-secondary">Cancel</a>', html=True)

    def test_unknown_id_404(self):
        """FR07: an unknown application id returns 404."""
        self.assertEqual(self.client.get(reverse("jobs:application_delete", args=[9999])).status_code, 404)
        self.assertEqual(self.client.post(reverse("jobs:application_delete", args=[9999])).status_code, 404)

    def test_list_has_delete_link(self):
        """FR07: each row of the list links to its delete confirmation."""
        self.assertContains(self.client.get("/"), f'href="{self.url}"')
