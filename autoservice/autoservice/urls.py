from django.contrib import admin
from django.urls import path, include
from autoserv.views import page_not_found
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "Панель администрирования Autoservice"
admin.site.index_title = "Автосервис - управление услугами"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('autoserv.urls')),
    path('users/', include('users.urls', namespace='users')),
]

handler404 = page_not_found

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)