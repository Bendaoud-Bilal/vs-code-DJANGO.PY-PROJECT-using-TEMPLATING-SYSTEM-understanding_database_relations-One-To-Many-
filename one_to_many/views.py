from django.shortcuts import render
from .models import Author


def home(request):
    authors = Author.objects.all()
    return render(request, "home.html", {"authors": authors})
