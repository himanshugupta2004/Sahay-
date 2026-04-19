from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from caregivers.models import CaregiverProfile
from .forms import BookingForm
from .models import Booking


@login_required
def create_booking(request, caregiver_id):
    caregiver = get_object_or_404(CaregiverProfile, id=caregiver_id, verified=True)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.caregiver = caregiver
            booking.save()
            messages.success(request, 'Booking request sent successfully. Caregiver will respond soon.')
            return redirect('user_bookings')
    else:
        form = BookingForm()
    return render(request, 'bookings/booking_form.html', {'form': form, 'caregiver': caregiver})


@login_required
def user_booking_list(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'bookings/list.html', {'bookings': bookings})


@login_required
def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if booking.user != request.user and booking.caregiver.user != request.user:
        messages.error(request, 'You do not have permission to view this booking.')
        return redirect('home')
    return render(request, 'bookings/detail.html', {'booking': booking})
