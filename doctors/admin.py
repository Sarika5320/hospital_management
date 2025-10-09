from django.contrib import admin
from .models import Doctor, Department,Service


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'department', 'specialization', 'experience_years', 'is_active']
    list_filter = ['department', 'is_active']
    search_fields = ['full_name', 'specialization', 'user__username']
    exclude = ['user']  # hides the user field from the admin form

@admin.register(Service)
class ServicesAdmin(admin.ModelAdmin):
    list_display = ('name', 'department', 'is_active')  # Customize as needed
