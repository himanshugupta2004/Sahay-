from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'caregiver', 'booking_type', 'status', 'start_date', 'end_date', 'created_at']
    list_filter = ['status', 'booking_type']
    search_fields = ['user__username', 'caregiver__user__username']
    readonly_fields = ['created_at']
