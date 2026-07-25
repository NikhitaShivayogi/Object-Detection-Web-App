from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from detection import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_page, name='home'),
    path('upload/', views.upload_image, name='upload'),
    path('webcam/', views.webcam_page, name='webcam'),
    path('detect_frame/', views.detect_frame, name='detect_frame'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
