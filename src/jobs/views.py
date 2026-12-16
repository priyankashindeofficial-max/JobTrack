from django.shortcuts import render


def home(request):
    # Placeholder until ApplicationListView takes over this URL name.
    return render(request, "jobs/home.html")
