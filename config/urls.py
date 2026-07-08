"""
Loyiha darajasidagi URL'lar. Bu fayl TAYYOR.
accounts/ va courses/ ichidagi urls.py'larni SIZ to'ldirasiz.

[Custom User kengaytmasi darsi: development'da media (avatar) fayllar
ochilishi uchun oxirida static() qo'shildi.]
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home - hamma kira oladi (TZ 8-bo'lim)
    path('', TemplateView.as_view(template_name='home.html'), name='home'),

    path('accounts/', include('accounts.urls')),
    path('courses/', include('courses.urls')),
]

# Development'da yuklangan media fayllarni (avatar) ko'rsatish uchun:
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
