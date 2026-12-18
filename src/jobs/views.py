from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from .forms import ApplicationForm
from .models import Application


class ApplicationListView(ListView):
    model = Application
    context_object_name = "applications"


class ApplicationCreateView(SuccessMessageMixin, CreateView):
    model = Application
    form_class = ApplicationForm
    success_url = reverse_lazy("jobs:application_list")
    success_message = "Application for %(job_title)s at %(company_name)s added."
