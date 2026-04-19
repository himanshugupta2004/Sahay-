from django.contrib import admin
from .models import ElderProfile, Medicine


@admin.register(ElderProfile)
class ElderProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'user', 'medical_condition', 'created_at']
    search_fields = ['name', 'medical_condition', 'user__username']


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ['name', 'elder', 'time', 'active']
    list_filter = ['active']
    search_fields = ['name', 'elder__name']
