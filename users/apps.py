"""
App configuration for the users application.
"""

from django.apps import AppConfig


class UsersConfig(AppConfig):
    """Configuration for the users app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "users"
    verbose_name = "Users"

    def ready(self) -> None:
        """
        Import signal handlers when the app is ready.

        This ensures that groups and permissions are created
        automatically when users are saved.
        """
        from . import signals  # noqa: F401

