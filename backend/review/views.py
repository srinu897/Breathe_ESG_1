from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Review
from .serializers import ReviewSerializer

from .services.approval_service import (
    approve_review,
    reject_review
)


class ReviewListView(
    generics.ListAPIView
):

    queryset = Review.objects.all().order_by(
        "-created_at"
    )

    serializer_class = ReviewSerializer


class ReviewDetailView(
    generics.RetrieveAPIView
):

    queryset = Review.objects.all()

    serializer_class = ReviewSerializer


class ApproveReviewView(APIView):

    def patch(self, request, pk):

        try:
            review = Review.objects.get(
                pk=pk
            )

        except Review.DoesNotExist:

            return Response(
                {"error": "Review not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        reviewer = request.data.get(
            "reviewed_by",
            "Analyst"
        )

        comments = request.data.get(
            "comments",
            ""
        )

        approve_review(
            review,
            reviewer,
            comments
        )

        return Response(
            {
                "message":
                "Review approved"
            }
        )


class RejectReviewView(APIView):

    def patch(self, request, pk):

        try:
            review = Review.objects.get(
                pk=pk
            )

        except Review.DoesNotExist:

            return Response(
                {"error": "Review not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        reviewer = request.data.get(
            "reviewed_by",
            "Analyst"
        )

        comments = request.data.get(
            "comments",
            ""
        )

        reject_review(
            review,
            reviewer,
            comments
        )

        return Response(
            {
                "message":
                "Review rejected"
            }
        )