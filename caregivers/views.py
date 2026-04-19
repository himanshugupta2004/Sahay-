from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from .forms import CaregiverProfileForm, CaregiverSearchForm
from .models import CaregiverProfile
from bookings.models import Booking


def is_caregiver(user):
    return hasattr(user, 'profile') and user.profile.role == 'caregiver'


def caregiver_list(request):
    form = CaregiverSearchForm(request.GET or None)
    caregivers = CaregiverProfile.objects.filter(verified=True).order_by('-experience')
    if form.is_valid():
        experience = form.cleaned_data.get('experience')
        skills = form.cleaned_data.get('skills')
        availability = form.cleaned_data.get('availability')
        if experience is not None:
            caregivers = caregivers.filter(experience__gte=experience)
        if skills:
            caregivers = caregivers.filter(skills__icontains=skills)
        if availability:
            caregivers = caregivers.filter(availability__icontains=availability)
    return render(request, 'caregivers/list.html', {'caregivers': caregivers, 'form': form})


def caregiver_detail(request, pk):
    caregiver = get_object_or_404(CaregiverProfile, pk=pk, verified=True)
    return render(request, 'caregivers/detail.html', {'caregiver': caregiver})


@login_required
@user_passes_test(is_caregiver)
def caregiver_profile_edit(request):
    profile = request.user.caregiver_profile
    if request.method == 'POST':
        form = CaregiverProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your caregiver profile has been updated.')
            return redirect('caregiver_dashboard')
    else:
        form = CaregiverProfileForm(instance=profile)
    return render(request, 'caregivers/profile_edit.html', {'form': form})


@login_required
@user_passes_test(is_caregiver)
def caregiver_requests(request):
    profile = request.user.caregiver_profile
    requests = Booking.objects.filter(caregiver=profile).order_by('-created_at')
    return render(request, 'caregivers/requests.html', {'requests': requests})


@login_required
@user_passes_test(is_caregiver)
def respond_booking(request, booking_id, action):
    profile = request.user.caregiver_profile
    booking = get_object_or_404(Booking, pk=booking_id, caregiver=profile)
    if action == 'accept':
        booking.status = Booking.Status.ACCEPTED
        messages.success(request, 'Booking request accepted.')
    elif action == 'reject':
        booking.status = Booking.Status.REJECTED
        messages.warning(request, 'Booking request rejected.')
    booking.save()
    return redirect('caregiver_requests')
