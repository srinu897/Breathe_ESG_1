from django.db import models
from tenants.models import Tenant
from ingestion.models import RawRecord


class ActivityRecord(models.Model):

    ACTIVITY_TYPES = (
        ("FUEL", "FUEL"),
        ("PROCUREMENT", "PROCUREMENT"),
        ("ELECTRICITY", "ELECTRICITY"),
        ("TRAVEL", "TRAVEL"),
    )

    SCOPE_TYPES = (
        ("SCOPE1", "SCOPE1"),
        ("SCOPE2", "SCOPE2"),
        ("SCOPE3", "SCOPE3"),
    )

    tenant = models.ForeignKey(
        Tenant,
        on_delete=models.CASCADE,
        related_name="activities"
    )

    raw_record = models.ForeignKey(
        RawRecord,
        on_delete=models.CASCADE,
        related_name="activities"
    )

    activity_type = models.CharField(
        max_length=30,
        choices=ACTIVITY_TYPES
    )

    scope = models.CharField(
        max_length=20,
        choices=SCOPE_TYPES
    )

    quantity = models.FloatField()

    unit = models.CharField(
        max_length=50
    )

    normalized_quantity = models.FloatField()

    normalized_unit = models.CharField(
        max_length=50
    )

    is_suspicious = models.BooleanField(
        default=False
    )

    suspicious_reason = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.activity_type} - {self.id}"