from django.urls import path

from .views import (
    ActivityListView,
    ActivityDetailView,
    DashboardStatsView
)

urlpatterns = [

    path(
        "",
        ActivityListView.as_view(),
        name="activity-list"
    ),

    path(
        "<int:pk>/",
        ActivityDetailView.as_view(),
        name="activity-detail"
    ),

    path(
        "dashboard/stats/",
        DashboardStatsView.as_view(),
        name="dashboard-stats"
    ),
]