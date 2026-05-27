from rest_framework import generics

from .models import AuditLog
from .serializers import (
    AuditLogSerializer
)


class AuditLogListView(
    generics.ListAPIView
):

    queryset = AuditLog.objects.all().order_by(
        "-created_at"
    )

    serializer_class = (
        AuditLogSerializer
    )


class AuditLogDetailView(
    generics.RetrieveAPIView
):

    queryset = AuditLog.objects.all()

    serializer_class = (
        AuditLogSerializer
    )