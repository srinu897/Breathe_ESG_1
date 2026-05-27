from django.urls import path

from .views import (
    RegisterView,
    UserListView,
    UserDetailView
)

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

urlpatterns = [

    path(
        "",
        UserListView.as_view(),
        name="user-list"
    ),

    path(
        "register/",
        RegisterView.as_view(),
        name="register-user"
    ),

    path(
        "login/",
        TokenObtainPairView.as_view(),
        name="login"
    ),

    path(
        "refresh/",
        TokenRefreshView.as_view(),
        name="refresh"
    ),

    path(
        "<int:pk>/",
        UserDetailView.as_view(),
        name="user-detail"
    ),
]