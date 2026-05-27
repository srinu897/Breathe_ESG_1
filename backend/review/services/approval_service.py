from django.utils import timezone
from review.models import Review


def approve_review(
    review,
    reviewed_by,
    comments=""
):

    review.status = "APPROVED"
    review.reviewed_by = reviewed_by
    review.reviewed_at = timezone.now()
    review.comments = comments

    review.save()

    return review


def reject_review(
    review,
    reviewed_by,
    comments=""
):

    review.status = "REJECTED"
    review.reviewed_by = reviewed_by
    review.reviewed_at = timezone.now()
    review.comments = comments

    review.save()

    return review