"""
news/admin.py

Registers the Publisher, Article, and Newsletter models in the Django admin interface.
This allows editors and journalists to manage content directly from the admin panel.
"""

from django.contrib import admin
from .models import Publisher, Article, Newsletter


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    """
    Admin configuration for the Publisher model.
    Displays basic publisher information.
    """
    list_display = ("name", "description")
    search_fields = ("name",)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    """
    Admin configuration for the Article model.
    Editors can approve articles here, and signals will handle notifications.
    """
    list_display = ("title", "journalist", "publisher", "approved", "created_at")
    list_filter = ("approved", "publisher")
    search_fields = ("title", "body")
    autocomplete_fields = ("journalist", "publisher")

    def save_model(self, request, obj, form, change):
        """Custom save to log approving editor if approved in admin."""
        if obj.approved and not hasattr(obj, "approved_by"):
            obj.approved_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    """
    Admin configuration for the Newsletter model.
    """
    list_display = ("title", "publisher", "journalist", "created_at")
    list_filter = ("publisher",)
    search_fields = ("title", "body")
    autocomplete_fields = ("publisher", "journalist")
