from django import forms

from .models import Application, Task


class BootstrapFormMixin:
    """Adds Bootstrap classes to every widget, and marks fields with errors as invalid."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                css = "form-check-input"
            elif isinstance(widget, forms.Select):
                css = "form-select"
            else:
                css = "form-control"
            if self.is_bound and name in self.errors:
                css += " is-invalid"
            widget.attrs["class"] = css


class ApplicationForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Application
        fields = ["company_name", "job_title", "location", "application_date", "status", "notes"]
        widgets = {
            "application_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }


class TaskForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "application"]


class AnalyzerForm(BootstrapFormMixin, forms.Form):
    job_description = forms.CharField(
        label="Job description",
        widget=forms.Textarea(attrs={"rows": 12, "placeholder": "Paste the job description here"}),
    )
