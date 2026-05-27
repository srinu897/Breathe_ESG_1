from django.urls import path
from .views import TenantListCreateView

urlpatterns = [
    path("", TenantListCreateView.as_view()),
]