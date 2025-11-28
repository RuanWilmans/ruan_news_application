"""
Registration forms for different user roles.
"""

from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User, Role


class BaseRegistrationForm(UserCreationForm):
    """
    Base form that collects username, email and password.

    The concrete role is set in the child classes.
    """

    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def save(self, commit: bool = True) -> User:
        """Save user instance and return it."""
        user = super().save(commit=False)
        if commit:
            user.save()
        return user


class ReaderRegistrationForm(BaseRegistrationForm):
    """Register a new reader account."""

    def save(self, commit: bool = True) -> User:
        user = super().save(commit=False)
        user.role = Role.READER
        if commit:
            user.save()
        return user


class JournalistRegistrationForm(BaseRegistrationForm):
    """Register a new journalist account."""

    def save(self, commit: bool = True) -> User:
        user = super().save(commit=False)
        user.role = Role.JOURNALIST
        if commit:
            user.save()
        return user
