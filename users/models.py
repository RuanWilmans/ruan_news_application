"""
Custom user model for the Sports News Application.

The model supports three roles:
- reader
- journalist
- editor

Readers can subscribe to publishers and journalists so that
they can follow their favourite sources.
"""

from django.contrib.auth.models import AbstractUser
from django.db import models


class Role(models.TextChoices):
    """Possible roles a user can have on the platform."""
    READER = "reader", "Reader"
    JOURNALIST = "journalist", "Journalist"
    EDITOR = "editor", "Editor"


class User(AbstractUser):
    """
    Custom user model for the app.

    Extends Django's AbstractUser and adds:
    - role: what type of user this is
    - subscriptions_publishers: which publishers a reader follows
    - subscriptions_journalists: which journalists a reader follows
    """

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.READER,
        help_text="Determines whether the user is a reader, "
        "journalist or editor.",
    )

    subscriptions_publishers = models.ManyToManyField(
        "news.Publisher",
        blank=True,
        related_name="subscribed_readers",
        help_text="Publishers this reader is subscribed to.",
    )

    subscriptions_journalists = models.ManyToManyField(
        "self",
        blank=True,
        symmetrical=False,
        related_name="followers",
        help_text="Journalists this reader is subscribed to.",
    )

    def __str__(self) -> str:
        """Return the username and role for admin display."""
        return f"{self.username} ({self.role})"
