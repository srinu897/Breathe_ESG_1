from django.urls import path

from .views import (
    ReviewListView,
    ReviewDetailView,
    ApproveReviewView,
    RejectReviewView
)

urlpatterns = [

    path(
        "",
        ReviewListView.as_view(),
        name="review-list"
    ),

    path(
        "<int:pk>/",
        ReviewDetailView.as_view(),
        name="review-detail"
    ),

    path(
        "<int:pk>/approve/",
        ApproveReviewView.as_view(),
        name="approve-review"
    ),

    path(
        "<int:pk>/reject/",
        RejectReviewView.as_view(),
        name="reject-review"
    ),
]