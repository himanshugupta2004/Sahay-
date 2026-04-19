from django.urls import path
from . import views

urlpatterns = [
    path('create/<int:caregiver_id>/', views.create_booking, name='create_booking'),
    path('my/', views.user_booking_list, name='user_bookings'),
    path('<int:pk>/', views.booking_detail, name='booking_detail'),
]
