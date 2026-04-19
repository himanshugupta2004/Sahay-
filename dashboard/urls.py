from django.urls import path
from . import views

urlpatterns = [
    path('user/', views.user_dashboard, name='user_dashboard'),
    path('caregiver/', views.caregiver_dashboard, name='caregiver_dashboard'),
]
