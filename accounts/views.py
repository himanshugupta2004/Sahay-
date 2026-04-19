from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render, redirect
from .forms import UserRegistrationForm, CaregiverRegistrationForm, ProfileUpdateForm
from .models import Profile
from caregivers.models import CaregiverProfile


def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            profile = Profile.objects.get(user=user)
            profile.role = 'user'
            profile.save()
            login(request, user)
            messages.success(request, 'Account created successfully. Welcome to SAHAY!')
            return redirect('user_dashboard')
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})


def caregiver_register(request):
    if request.method == 'POST':
        form = CaregiverRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            profile = Profile.objects.get(user=user)
            profile.role = 'caregiver'
            profile.phone = form.cleaned_data.get('phone')
            profile.address = form.cleaned_data.get('address')
            profile.save()
            CaregiverProfile.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Caregiver account created successfully. Admin will verify your profile.')
            return redirect('caregiver_dashboard')
    else:
        form = CaregiverRegistrationForm()
    return render(request, 'accounts/caregiver_register.html', {'form': form})


class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'


class CustomLogoutView(LogoutView):
    template_name = 'registration/logged_out.html'


@login_required
def profile_update(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            if profile.role == 'caregiver':
                return redirect('caregiver_dashboard')
            return redirect('user_dashboard')
    else:
        form = ProfileUpdateForm(instance=profile)
    return render(request, 'accounts/profile_update.html', {'form': form})
