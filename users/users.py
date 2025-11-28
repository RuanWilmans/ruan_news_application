"""
users/views.py
--------------
Handles user registration and authentication pages
for the Sports News Application.
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm


def register(request):
    """
    Display and process the registration form.

    Creates a new user account and automatically logs them in
    after successful registration.
    """
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()

    context = {"form": form}
    return render(request, "registration/templates/users/register.html", context)
