from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import ActivityRecord
from .serializers import (
    ActivityRecordSerializer
)


class ActivityListView(
    generics.ListAPIView
):

    queryset = ActivityRecord.objects.all(
    ).order_by("-created_at")

    serializer_class = (
        ActivityRecordSerializer
    )


class ActivityDetailView(
    generics.RetrieveAPIView
):

    queryset = ActivityRecord.objects.all()

    serializer_class = (
        ActivityRecordSerializer
    )


class DashboardStatsView(APIView):

    def get(self, request):

        total = ActivityRecord.objects.count()

        suspicious = (
            ActivityRecord.objects.filter(
                is_suspicious=True
            ).count()
        )

        scope1 = (
            ActivityRecord.objects.filter(
                scope="SCOPE1"
            ).count()
        )

        scope2 = (
            ActivityRecord.objects.filter(
                scope="SCOPE2"
            ).count()
        )

        scope3 = (
            ActivityRecord.objects.filter(
                scope="SCOPE3"
            ).count()
        )

        return Response({
            "total_records": total,
            "suspicious_records": suspicious,
            "scope1_records": scope1,
            "scope2_records": scope2,
            "scope3_records": scope3
        })