from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from . import analyzer
from .forms import AnalyzerForm, ApplicationForm, TaskForm
from .models import Application, Task


class FormErrorMessageMixin:
    def form_invalid(self, form):
        messages.error(self.request, "Please correct the errors below.")
        return super().form_invalid(form)


class ApplicationListView(ListView):
    model = Application
    context_object_name = "applications"

    def get_selected_status(self):
        status = self.request.GET.get("status", "")
        # An unknown value means "All", so a stale or edited URL never breaks the list.
        return status if status in Application.Status.values else ""

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.get_selected_status()
        return queryset.filter(status=status) if status else queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["status_choices"] = Application.Status.choices
        context["selected_status"] = self.get_selected_status()
        context["has_any_application"] = Application.objects.exists()
        return context


class ApplicationCreateView(FormErrorMessageMixin, SuccessMessageMixin, CreateView):
    model = Application
    form_class = ApplicationForm
    success_url = reverse_lazy("jobs:application_list")
    success_message = "Application for %(job_title)s at %(company_name)s added."


class ApplicationUpdateView(FormErrorMessageMixin, SuccessMessageMixin, UpdateView):
    model = Application
    form_class = ApplicationForm
    success_url = reverse_lazy("jobs:application_list")
    success_message = "Application for %(job_title)s at %(company_name)s updated."


class ApplicationDeleteView(SuccessMessageMixin, DeleteView):
    model = Application
    success_url = reverse_lazy("jobs:application_list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["task_count"] = self.object.tasks.count()
        return context

    def get_success_message(self, cleaned_data):
        # The delete form has no fields, so the message comes from the deleted object.
        return f"Application for {self.object.job_title} at {self.object.company_name} deleted."


class TaskListView(ListView):
    queryset = Task.objects.select_related("application")
    context_object_name = "tasks"


class TaskCreateView(FormErrorMessageMixin, SuccessMessageMixin, CreateView):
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


def analyzer_view(request):
    available = analyzer.is_available()
    form = AnalyzerForm(request.POST) if request.method == "POST" else AnalyzerForm()
    result = None
    if request.method == "POST" and available and form.is_valid():
        try:
            result = analyzer.analyze(form.cleaned_data["job_description"])
        except analyzer.AnalyzerError as exc:
            messages.error(request, str(exc))
    sections = None
    if result:
        sections = [
            ("Technical skills", result["skills"]),
            ("Qualifications", result["qualifications"]),
            ("Key responsibilities", result["responsibilities"]),
            ("Keywords", result["keywords"]),
        ]
    return render(request, "jobs/analyzer.html", {"form": form, "available": available, "sections": sections})
