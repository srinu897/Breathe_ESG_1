from django.db import models
from tenants.models import Tenant


class DataSource(models.Model):

    SOURCE_CHOICES = (
        ("SAP", "SAP"),
        ("UTILITY", "UTILITY"),
        ("TRAVEL", "TRAVEL"),
    )

    tenant = models.ForeignKey(
        Tenant,
        on_delete=models.CASCADE,
        related_name="sources"
    )

    source_type = models.CharField(
        max_length=20,
        choices=SOURCE_CHOICES
    )

    file_name = models.CharField(max_length=255)

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    uploaded_by = models.CharField(
        max_length=255,
        blank=True
    )

    def __str__(self):
        return f"{self.source_type} - {self.file_name}"


class RawRecord(models.Model):

    STATUS_CHOICES = (
        ("PENDING", "PENDING"),
        ("PARSED", "PARSED"),
        ("FAILED", "FAILED"),
    )

    data_source = models.ForeignKey(
        DataSource,
        on_delete=models.CASCADE,
        related_name="records"
    )

    raw_data = models.JSONField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    error_message = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return str(self.id)