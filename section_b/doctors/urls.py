from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DoctorViewSet

# Task 2: Register viewset with DefaultRouter
# This auto-generates all CRUD endpoints
router = DefaultRouter()
router.register(r'doctors', DoctorViewSet, basename='doctor')

urlpatterns = [
    path('', include(router.urls)),
]
