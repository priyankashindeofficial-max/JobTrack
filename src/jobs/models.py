from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


def no_future_date(value):
    if value > timezone.localdate():
        raise ValidationError("The application date cannot be in the future.")


class Application(models.Model):
    class Status(models.TextChoices):
        APPLIED = "applied", "Applied"
        INTERVIEW = "interview", "Interview"
        OFFER = "offer", "Offer Received"
        REJECTED = "rejected", "Rejected"
        WITHDRAWN = "withdrawn", "Withdrawn"

    company_name = models.CharField(max_length=200)
    job_title = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    application_date = models.DateField(default=timezone.localdate, validators=[no_future_date])
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.APPLIED)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-application_date", "-id"]

    def __str__(self):
        return f"{self.job_title} at {self.company_name}"


class Task(models.Model):
    title = models.CharField(max_length=200)
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name="tasks")
    done = models.BooleanField(default=False)

    class Meta:
        ordering = ["done", "-id"]

    def __str__(self):
        return self.title
