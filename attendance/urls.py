from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from django.urls import path
from . import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('attendance.urls')),
]

urlpatterns = [
    path("", views.home),
    path("add_student/", views.add_student),
    path("mark_attendance/", views.mark_attendance),
    path("students/", views.get_students),
    path("attendances/", views.attendances),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
