"""
Serializers for converting model instances to JSON for the API.
"""

from rest_framework import serializers

from .models import Article


class ArticleSerializer(serializers.ModelSerializer):
    """
    Serializer for Article objects.

    Returns a JSON representation of an article together with
    the names of the related publisher and journalist.
    """

    publisher = serializers.StringRelatedField()
    journalist = serializers.StringRelatedField()

    class Meta:
        model = Article
        # Use all model fields so we never mismatch names
        fields = "__all__"
