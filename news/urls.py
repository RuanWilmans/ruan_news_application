"""
news/urls.py
-------------
URL configuration for the News application.

This module defines routes for:
- home: public homepage with approved articles
- publisher_detail: articles for a single publisher
- review_articles: list of articles waiting for approval
"""

from django.urls import path

from . import views

urlpatterns = [
    path(
        "",
        views.home,
        name="home",
    ),
    path(
        "publisher/<int:publisher_id>/",
        views.publisher_detail,
        name="publisher_detail",
    ),
    path(
        "review/",
        views.review_articles,
        name="review_articles",
    ),
]
