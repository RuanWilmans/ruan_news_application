"""
News Application Models
------------------------
This module defines the database models used in the Sports News Application.

The models support the publishing workflow where journalists write articles,
editors approve them, and publishers manage their assigned contributors.

Models:
    Publisher: Stores publisher information and assigned editors/journalists.
    Article: Represents a written news article linked to a journalist.
    Newsletter: Represents a newsletter that can be created and sent out.

These models integrate with the custom User model to manage user roles
(Reader, Journalist, Editor) within the system.
"""

from django.db import models
from django.conf import settings
from django.utils import timezone


class Publisher(models.Model):
    """
    Represents a news publisher responsible for hosting and managing articles.

    A publisher can have multiple editors and journalists assigned to them.
    Editors review and approve articles, while journalists create content.
    """
    name = models.CharField(
        max_length=200,
        unique=True,
        help_text="Name of the publishing organization."
    )
    description = models.TextField(
        blank=True,
        help_text="Short description or bio of the publisher."
    )
    editors = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="editor_publishers",
        blank=True,
        help_text="Editors responsible for approving articles under this publisher."
    )
    journalists = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="journalist_publishers",
        blank=True,
        help_text="Journalists who write articles for this publisher."
    )

    def __str__(self):
        """Return a readable name for admin display."""
        return self.name


class Article(models.Model):
    """
    Represents a news article created by a journalist and reviewed by an editor.

    Articles include a title, body content, and timestamps. An editor may mark
    the article as approved, making it visible on the public site.
    """
    title = models.CharField(
        max_length=255,
        help_text="Headline or title of the article."
    )
    body = models.TextField(
        help_text="Main content of the article."
    )
    publisher = models.ForeignKey(
        Publisher,
        on_delete=models.CASCADE,
        related_name="articles",
        null=True,
        blank=True,
        help_text="Publisher associated with this article."
    )
    journalist = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="articles",
        null=True,
        blank=True,
        help_text="Journalist who wrote the article."
    )
    approved = models.BooleanField(
        default=False,
        help_text="Indicates whether the article has been approved by an editor."
    )
    created_at = models.DateTimeField(
        default=timezone.now,
        help_text="Date and time when the article was created."
    )

    class Meta:
        """Define ordering and display names for admin."""
        ordering = ["-created_at"]
        verbose_name = "Article"
        verbose_name_plural = "Articles"

    def __str__(self):
        """Return the article title for admin display."""
        return self.title


class Newsletter(models.Model):
    """
    Represents a newsletter created by a journalist or publisher.

    Newsletters summarise recent articles and may be distributed to readers
    or subscribers depending on the application's email settings.
    """
    title = models.CharField(
        max_length=255,
        help_text="Title of the newsletter."
    )
    body = models.TextField(
        help_text="Body text of the newsletter."
    )
    publisher = models.ForeignKey(
        Publisher,
        on_delete=models.CASCADE,
        related_name="newsletters",
        null=True,
        blank=True,
        help_text="Publisher associated with the newsletter."
    )
    journalist = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="newsletters",
        null=True,
        blank=True,
        help_text="Journalist who wrote the newsletter."
    )
    created_at = models.DateTimeField(
        default=timezone.now,
        help_text="Date and time when the newsletter was created."
    )

    class Meta:
        """Define ordering and display names for admin."""
        ordering = ["-created_at"]
        verbose_name = "Newsletter"
        verbose_name_plural = "Newsletters"

    def __str__(self):
        """Return the newsletter title for admin display."""
        return self.title
