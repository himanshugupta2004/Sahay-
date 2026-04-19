from django.urls import path
from . import views

urlpatterns = [
    path('elders/', views.elder_list, name='elder_list'),
    path('elders/add/', views.elder_add, name='elder_add'),
    path('medicines/', views.medicine_list, name='medicine_list'),
    path('medicines/add/', views.medicine_add, name='medicine_add'),
    path('medicines/<int:pk>/edit/', views.medicine_edit, name='medicine_edit'),
]
