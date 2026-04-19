from django.contrib import admin
from .models import CaregiverProfile


@admin.register(CaregiverProfile)
class CaregiverProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'experience', 'price_per_day', 'verified', 'rating']
    list_filter = ['verified', 'experience']
    search_fields = ['user__username', 'skills', 'availability']
    readonly_fields = ['created_at']
