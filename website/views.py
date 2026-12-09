
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage


def home(request):
    if request.method == "POST":
        ContactMessage.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            subject=request.POST.get("subject"),
            message=request.POST.get("message")
        )

        messages.success(
            request,
            "Your message has been sent successfully!"
        )

        return redirect("home")

    return render(request, "website/home.html")


def about(request):
    return render(request, "website/about.html")


def services(request):
    return render(request, "website/services.html")


def portfolio(request):
    return render(request, "website/portfolio.html")
