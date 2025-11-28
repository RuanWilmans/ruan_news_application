"""
core/urls.py
------------
Main URL configuration for the News Application.

Includes routes for:
- Home and article pages (news app)
- User authentication (login/logout/password reset)
- User registration (custom signup)
- Admin panel
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Admin site
    path("admin/", admin.site.urls),

    # User registration + custom logout (must come BEFORE auth.urls)
    path("accounts/", include("users.urls")),

    # Built-in auth views (login, password reset, etc.)
    path("accounts/", include("django.contrib.auth.urls")),

    # News application pages (home, publishers, articles)
    path("", include("news.urls")),
]

