from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("", include("core.urls")),
    path("accounts/", include("accounts.urls")),
    path("members/", include("members.urls")),
    path("trainers/", include("trainers.urls")),
    path("membership/", include("membership.urls")),
    path("classes/", include("classes.urls")),
    path("reservations/", include("reservations.urls")),
    path("attendance/", include("attendance.urls")),
    path("administration/", include("administration.urls")),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
