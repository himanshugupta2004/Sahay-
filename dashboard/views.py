from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from caregivers.models import CaregiverProfile
from bookings.models import Booking
from medicines.models import ElderProfile, Medicine


def home(request):
    caregivers = CaregiverProfile.objects.filter(verified=True).order_by('-experience')[:6]
    return render(request, 'dashboard/home.html', {'caregivers': caregivers})


def is_user(user):
    return hasattr(user, 'profile') and user.profile.role == 'user'


def is_caregiver(user):
    return hasattr(user, 'profile') and user.profile.role == 'caregiver'


@login_required
def user_dashboard(request):
    if not is_user(request.user):
        messages.error(request, 'Access denied. User dashboard only available to family managers.')
        return redirect('home')
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')[:8]
    elders = ElderProfile.objects.filter(user=request.user)
    medicines = Medicine.objects.filter(elder__user=request.user).order_by('time')[:6]
    hired = CaregiverProfile.objects.filter(bookings__user=request.user).distinct()[:6]
    return render(request, 'dashboard/user_dashboard.html', {
        'bookings': bookings,
        'elders': elders,
        'medicines': medicines,
        'hired': hired,
    })


@login_required
def caregiver_dashboard(request):
    if not is_caregiver(request.user):
        messages.error(request, 'Access denied. Caregiver dashboard only available to caregivers.')
        return redirect('home')
    profile = request.user.caregiver_profile
    requests = Booking.objects.filter(caregiver=profile).order_by('-created_at')[:10]
    return render(request, 'dashboard/caregiver_dashboard.html', {
        'profile': profile,
        'requests': requests,
    })
