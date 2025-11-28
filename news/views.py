"""
news/views.py
--------------
This module handles the main view logic for the Sports News Application.

Views:
    home: Shows all approved sports articles on the public homepage.
    publisher_detail: Shows information about a single publisher and
        the articles that have been approved for them.
    review_articles: Allows authenticated users to view all articles
        that still need approval.

These views work with the templates stored in:
    news/templates/news/
"""

from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Article, Publisher


def home(request: HttpRequest) -> HttpResponse:
    """
    Display the homepage showing all approved sports articles.

    This page is visible to all users, including guests.

    Args:
        request: The incoming HTTP request.

    Returns:
        HttpResponse: Rendered homepage with a list of approved articles.
    """
    articles = Article.objects.filter(approved=True).order_by("-created_at")

    context = {"articles": articles}
    return render(request, "news/home.html", context)


def publisher_detail(request: HttpRequest, publisher_id: int) -> HttpResponse:
    """
    Display details for a single publisher and their approved articles.

    Args:
        request: The incoming HTTP request.
        publisher_id: The ID of the publisher to display.

    Returns:
        HttpResponse: Rendered publisher detail page.
    """
    publisher = get_object_or_404(Publisher, pk=publisher_id)

    articles = Article.objects.filter(
        publisher=publisher,
        approved=True
    ).order_by("-created_at")

    context = {
        "publisher": publisher,
        "articles": articles,
    }
    return render(request, "news/publisher_detail.html", context)


@login_required
def review_articles(request: HttpRequest) -> HttpResponse:
    """
    Display a list of all articles that still need approval.

    Only logged-in users can access this view.

    Args:
        request: The incoming HTTP request.

    Returns:
        HttpResponse: Rendered page showing all unapproved articles.
    """
    pending_articles = Article.objects.filter(approved=False).order_by("-created_at")

    context = {"pending_articles": pending_articles}
    return render(request, "news/review_articles.html", context)
