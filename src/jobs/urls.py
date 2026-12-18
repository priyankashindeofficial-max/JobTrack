from django.urls import path

from . import views

app_name = "jobs"

urlpatterns = [
    path("", views.ApplicationListView.as_view(), name="application_list"),
    path("applications/new/", views.ApplicationCreateView.as_view(), name="application_create"),
    path("applications/<int:pk>/edit/", views.ApplicationUpdateView.as_view(), name="application_update"),
    path("applications/<int:pk>/delete/", views.ApplicationDeleteView.as_view(), name="application_delete"),
    path("tasks/", views.TaskListView.as_view(), name="task_list"),
    path("tasks/new/", views.TaskCreateView.as_view(), name="task_create"),
    path("tasks/<int:pk>/toggle/", views.task_toggle, name="task_toggle"),
    path("analyzer/", views.analyzer_view, name="analyzer"),
]
