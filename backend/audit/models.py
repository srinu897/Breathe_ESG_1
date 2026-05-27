from django.db import models
from activities.models import ActivityRecord


class AuditLog(models.Model):

    ACTION_CHOICES = (
        ("CREATED", "CREATED"),
        ("UPDATED", "UPDATED"),
        ("APPROVED", "APPROVED"),
        ("REJECTED", "REJECTED"),
    )

    activity_record = models.ForeignKey(
        ActivityRecord,
        on_delete=models.CASCADE,
        related_name="audit_logs"
    )

    action = models.CharField(
        max_length=20,
        choices=ACTION_CHOICES
    )

    performed_by = models.CharField(
        max_length=255
    )

    before_data = models.JSONField(
        blank=True,
        null=True
    )

    after_data = models.JSONField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"{self.activity_record.id} - "
            f"{self.action}"
        )