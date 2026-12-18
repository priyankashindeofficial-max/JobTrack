from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import ApplicationForm
from .models import Application


def home(request):
    # Placeholder until ApplicationListView takes over this URL name.
    return render(request, "jobs/home.html")


class ApplicationCreateView(SuccessMessageMixin, CreateView):
    model = Application
    form_class = ApplicationForm
    success_url = reverse_lazy("jobs:application_list")
    success_message = "Application for %(job_title)s at %(company_name)s added."
