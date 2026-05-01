"""
Serializers for Note model.
"""
from rest_framework import serializers


class NoteSerializer(serializers.Serializer):
    """Serializer for Note data."""
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(required=False, allow_blank=True)
    content = serializers.CharField(required=False, allow_blank=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    def validate(self, data):
        """Validate that at least title or content is provided."""
        if not data.get('title') and not data.get('content'):
            raise serializers.ValidationError(
                "At least one of title or content is required."
            )
        return data
