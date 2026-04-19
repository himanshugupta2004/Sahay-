from django.contrib import admin
from django.urls import path, include
from dashboard import views as dashboard_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard_views.home, name='home'),
    path('accounts/', include('accounts.urls')),
    path('caregivers/', include('caregivers.urls')),
    path('bookings/', include('bookings.urls')),
    path('medicines/', include('medicines.urls')),
    path('dashboard/', include('dashboard.urls')),
]
