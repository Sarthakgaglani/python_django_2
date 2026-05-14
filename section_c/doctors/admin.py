from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display   = ['name', 'specialization', 'city', 'experience_years', 'phone', 'email']
    list_filter    = ['specialization', 'city']
    search_fields  = ['name', 'specialization', 'city', 'email']
    ordering       = ['name']
    readonly_fields = ['created_at', 'updated_at']
