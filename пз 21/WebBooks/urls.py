from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('catalog.urls')),
    # Встроенные представления Django: login, logout, password_reset и др.
    path('accounts/', include('django.contrib.auth.urls')),
    path('admin/', admin.site.urls),
]

# раздача медиафайлов только при локальной разработке
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
