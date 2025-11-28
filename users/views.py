"""
users/views.py
--------------
Views for handling user registration for the Sports News Application.

This module provides:
- a landing page where the user chooses which role to register as
- dedicated views for registering readers and journalists
- a logout view that signs the user out and redirects to the home page
"""

from django.contrib.auth import login, logout
from django.shortcuts import redirect, render

from .forms import ReaderRegistrationForm, JournalistRegistrationForm


def register(request):
    """
    Display the registration landing page.

    The template rendered by this view should present links or buttons
    that allow the user to choose which type of account to create
    (for example: reader or journalist).
    """
    return render(request, "users/register.html")


def register_reader(request):
    """
    Handle registration of a new reader.

    Uses ``ReaderRegistrationForm`` which sets the user's role to
    ``Role.READER``. When the form is valid, the new user is saved,
    logged in and redirected to the home page.
    """
    if request.method == "POST":
        form = ReaderRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = ReaderRegistrationForm()

    context = {"form": form, "role_label": "Reader"}
    return render(request, "users/register_role.html", context)


def register_journalist(request):
    """
    Handle registration of a new journalist.

    Uses ``JournalistRegistrationForm`` which sets the user's role to
    ``Role.JOURNALIST``. When the form is valid, the new user is saved,
    logged in and redirected to the home page.
    """
    if request.method == "POST":
        form = JournalistRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = JournalistRegistrationForm()

    context = {"form": form, "role_label": "Journalist"}
    return render(request, "users/register_role.html", context)


def user_logout(request):
    """
    Log out the currently authenticated user and redirect home.

    This view accepts both GET and POST requests so that the logout
    action can be triggered from a simple link in the navigation bar.
    """
    logout(request)
    return redirect("home")
