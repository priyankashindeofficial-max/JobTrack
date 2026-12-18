from datetime import date, timedelta

from django.test import TestCase
from django.urls import reverse

from jobs.models import Application


def valid_data(**overrides):
    data = {
        "company_name": "Acme GmbH",
        "job_title": "Junior Developer",
        "location": "Kufstein",
        "application_date": date.today().isoformat(),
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
        tomorrow = (date.today() + timedelta(days=1)).isoformat()
        response = self.client.post(self.url, valid_data(application_date=tomorrow))
        self.assertFormError(
            response.context["form"], "application_date", "The application date cannot be in the future."
        )
        self.assertEqual(Application.objects.count(), 0)

    def test_today_is_accepted(self):
        """FR01: today's date is valid."""
        self.client.post(self.url, valid_data())
        self.assertEqual(Application.objects.get().application_date, date.today())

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
        self.assertEqual(form["application_date"].value(), date.today())
