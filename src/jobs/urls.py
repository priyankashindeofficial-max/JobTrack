from django.urls import path

from . import views

app_name = "jobs"

urlpatterns = [
    path("", views.ApplicationListView.as_view(), name="application_list"),
    path("applications/new/", views.ApplicationCreateView.as_view(), name="application_create"),
]
