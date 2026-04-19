from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('caregiver-register/', views.caregiver_register, name='caregiver_register'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('profile/', views.profile_update, name='profile_update'),
]
