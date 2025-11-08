from django.contrib import admin
from django.urls import path, include

# NEW IMPORTS: Required for serving media files (photos, PDFs)
from django.conf import settings
from django.conf.urls.static import static 


urlpatterns = [
    # Django Admin Panel
    path('admin/', admin.site.urls),
    
    # Core Application URLs (likely includes home, staff, fees, admission info)
    path('', include('core.urls')), 
    
    # Courses Application URLs (likely includes the application form)
    # The application view was defined under '/apply/', so we'll use that prefix.
    path('apply/', include('courses.urls')), 
]

# MEDIA FILES CONFIGURATION (IMPORTANT for development)
# This serves files uploaded by admins (Staff Photos, Syllabus PDFs) only when DEBUG is True.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)