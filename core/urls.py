from django.contrib import admin
from django.urls import path, include

from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),

    # Application URLs
    path('', include('home.urls')),
    path('projects', include('projects.urls')),
    path('history', include('history.urls')),
    path('blogs', include('blogs.urls')),
    path('contact', include('contact.urls')),
    path('layouts', include('layouts.urls')),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)