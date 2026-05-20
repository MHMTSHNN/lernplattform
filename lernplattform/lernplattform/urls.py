from django.contrib import admin
from django.shortcuts import redirect
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", lambda request: redirect("api/docs/")),

    # API Docs (Swagger)
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"),
         name="swagger-ui"),

    # Apps
    path("api/auth/",     include("users.urls")),
    path("api/courses/",  include("courses.urls")),
    path("api/quizzes/",  include("quizzes.urls")),
    path("api/progress/", include("progress.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
