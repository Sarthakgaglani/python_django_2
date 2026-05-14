from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('doctors.urls')),

    # DRF Browsable API login/logout (API Documentation)
    path('api-auth/', include('rest_framework.urls')),
]
