from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, ListView

from .forms import ApplicationForm, TaskForm
from .models import Application, Task


class ApplicationListView(ListView):
    model = Application
    context_object_name = "applications"


class ApplicationCreateView(SuccessMessageMixin, CreateView):
    model = Application
    form_class = ApplicationForm
    success_url = reverse_lazy("jobs:application_list")
    success_message = "Application for %(job_title)s at %(company_name)s added."


class TaskListView(ListView):
    queryset = Task.objects.select_related("application")
    context_object_name = "tasks"


class TaskCreateView(SuccessMessageMixin, CreateView):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy("jobs:task_list")
    success_message = 'Task "%(title)s" added.'

    def dispatch(self, request, *args, **kwargs):
        self.has_applications = Application.objects.exists()
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        # A task always needs an application, so refuse the POST outright when there is none.
        if not self.has_applications:
            return self.get(request, *args, **kwargs)
        return super().post(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["has_applications"] = self.has_applications
        return context


@require_POST
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.done = "done" in request.POST
    task.save(update_fields=["done"])
    return redirect("jobs:task_list")
