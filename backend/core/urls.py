from django.http import JsonResponse
from django.contrib import admin
from django.urls import path, include


def home(request):
    return JsonResponse({
        "status": "running",
        "project": "Breathe ESG"
    })


urlpatterns = [
    path("", home),

    path("admin/", admin.site.urls),

    path("api/tenants/", include("tenants.urls")),
    path("api/ingestion/", include("ingestion.urls")),
    path("api/activities/", include("activities.urls")),
    path("api/review/", include("review.urls")),
    path("api/audit/", include("audit.urls")),
    path("api/auth/", include("users.urls")),
]