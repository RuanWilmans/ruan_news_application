"""
Signals for automatically assigning users to groups based on their role.
"""

from django.contrib.auth.models import Group, Permission
from django.db.models.signals import post_migrate, post_save
from django.dispatch import receiver

from .models import User, Role


GROUP_PERMISSIONS = {
    "Reader": [],
    "Journalist": [
        "add_article",
        "change_article",
        "delete_article",
        "add_newsletter",
        "change_newsletter",
        "delete_newsletter",
    ],
    "Editor": [
        "change_article",
        "delete_article",
        "change_newsletter",
        "delete_newsletter",
    ],
}


@receiver(post_migrate)
def create_default_groups(sender, **kwargs):
    """
    Create the three standard groups and attach basic permissions.

    This runs after migrations and makes sure the groups exist even
    on a fresh database.
    """
    for group_name, perm_codenames in GROUP_PERMISSIONS.items():
        group, _ = Group.objects.get_or_create(name=group_name)

        for codename in perm_codenames:
            try:
                permission = Permission.objects.get(codename=codename)
                group.permissions.add(permission)
            except Permission.DoesNotExist:
                # If a permission does not exist yet we simply skip it.
                continue


@receiver(post_save, sender=User)
def add_user_to_group(sender, instance: User, created: bool, **kwargs):
    """
    Put the user into the correct group when they are created.

    The group names match the capitalised role values:
    - reader -> Reader
    - journalist -> Journalist
    - editor -> Editor
    """
    if not created:
        return

    role_to_group = {
        Role.READER: "Reader",
        Role.JOURNALIST: "Journalist",
        Role.EDITOR: "Editor",
    }

    group_name = role_to_group.get(instance.role)
    if not group_name:
        return

    try:
        group = Group.objects.get(name=group_name)
        instance.groups.add(group)
    except Group.DoesNotExist:
        # Groups should exist from post_migrate, but we fail quietly if not.
        pass

