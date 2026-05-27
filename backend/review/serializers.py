from rest_framework import serializers

from .models import Review


class ReviewSerializer(
    serializers.ModelSerializer
):

    activity_id = serializers.IntegerField(
        source="activity_record.id",
        read_only=True
    )

    activity_type = serializers.CharField(
        source="activity_record.activity_type",
        read_only=True
    )

    quantity = serializers.FloatField(
        source="activity_record.quantity",
        read_only=True
    )

    unit = serializers.CharField(
        source="activity_record.unit",
        read_only=True
    )

    scope = serializers.CharField(
        source="activity_record.scope",
        read_only=True
    )

    is_suspicious = serializers.BooleanField(
        source="activity_record.is_suspicious",
        read_only=True
    )

    suspicious_reason = serializers.CharField(
        source="activity_record.suspicious_reason",
        read_only=True
    )

    class Meta:

        model = Review

        fields = [
            "id",
            "status",

            "activity_id",
            "activity_type",

            "quantity",
            "unit",

            "scope",

            "is_suspicious",
            "suspicious_reason",

            "reviewed_by",
            "reviewed_at",
            "comments",

            "created_at",
            "updated_at"
        ]