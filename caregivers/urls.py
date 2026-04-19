from django.urls import path
from . import views

urlpatterns = [
    path('', views.caregiver_list, name='caregiver_list'),
    path('<int:pk>/', views.caregiver_detail, name='caregiver_detail'),
    path('profile/edit/', views.caregiver_profile_edit, name='caregiver_profile_edit'),
    path('requests/', views.caregiver_requests, name='caregiver_requests'),
    path('requests/<int:booking_id>/<str:action>/', views.respond_booking, name='respond_booking'),
]
