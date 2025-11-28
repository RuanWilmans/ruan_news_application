"""
users/urls.py
-------------
URL patterns for all user registration and authentication routes
in the Sports News Application.
"""

from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    # Login (uses the template in users/templates/users/login.html)
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="users/login.html"),
        name="login",
    ),

    # Landing page where the user chooses a role
    path(
        "register/",
        views.register,
        name="register",
    ),

    # Register as a reader
    path(
        "register/reader/",
        views.register_reader,
        name="register_reader",
    ),

    # Register as a journalist
    path(
        "register/journalist/",
        views.register_journalist,
        name="register_journalist",
    ),

    # Logout route (custom logout view)
    path(
        "logout/",
        views.user_logout,
        name="logout",
    ),
]


