"""
API views for the Sports News application.

These views expose read-only endpoints for approved content:

    /api/articles/                   -> list of approved articles
    /api/articles/<id>/              -> details for a single article
    /api/publishers/<id>/articles/   -> approved articles for a publisher
    /api/journalists/<id>/articles/  -> approved articles for a journalist

The endpoints are mainly used to show verified content that has already
been approved by editors.
"""

from typing import Any

from django.contrib.auth import get_user_model
from django.db.models import QuerySet
from rest_framework import generics, viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Article, Publisher
from .serializers import ArticleSerializer

User = get_user_model()


class ArticleViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Read-only view set for working with approved articles.

    This view set is used by the router and provides:

        - /api/articles/      (list)
        - /api/articles/<id>/ (detail)
    """

    serializer_class = ArticleSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self) -> QuerySet[Article]:
        """
        Return only approved articles ordered by newest first.

        Using select_related helps reduce the number of database queries
        when accessing the publisher or journalist for each article.
        """
        return (
            Article.objects.filter(approved=True)
            .select_related("publisher", "journalist")
            .order_by("-created_at")
        )


class PublisherArticlesView(generics.ListAPIView):
    """
    List approved articles for a specific publisher.

    URL pattern:
        /api/publishers/<pk>/articles/
    """

    serializer_class = ArticleSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self) -> QuerySet[Article]:
        """
        Filter approved articles by the given publisher ID from the URL.

        Returns:
            QuerySet[Article]: Approved articles linked to the publisher.
        """
        publisher_id: int = int(self.kwargs["pk"])
        return (
            Article.objects.filter(approved=True, publisher_id=publisher_id)
            .select_related("publisher", "journalist")
            .order_by("-created_at")
        )


class JournalistArticlesView(generics.ListAPIView):
    """
    List approved articles for a specific journalist (user).

    URL pattern:
        /api/journalists/<pk>/articles/
    """

    serializer_class = ArticleSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self) -> QuerySet[Article]:
        """
        Filter approved articles by the given journalist (user) ID.

        Returns:
            QuerySet[Article]: Approved articles written by the journalist.
        """
        journalist_id: int = int(self.kwargs["pk"])
        return (
            Article.objects.filter(approved=True, journalist_id=journalist_id)
            .select_related("publisher", "journalist")
            .order_by("-created_at")
        )
