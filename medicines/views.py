from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ElderProfileForm, MedicineForm
from .models import ElderProfile, Medicine


@login_required
def elder_list(request):
    elders = ElderProfile.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'medicines/elder_list.html', {'elders': elders})


@login_required
def elder_add(request):
    if request.method == 'POST':
        form = ElderProfileForm(request.POST)
        if form.is_valid():
            elder = form.save(commit=False)
            elder.user = request.user
            elder.save()
            messages.success(request, 'Elder profile added successfully.')
            return redirect('elder_list')
    else:
        form = ElderProfileForm()
    return render(request, 'medicines/elder_form.html', {'form': form})


@login_required
def medicine_list(request):
    medicines = Medicine.objects.filter(elder__user=request.user).order_by('time')
    return render(request, 'medicines/medicine_list.html', {'medicines': medicines})


@login_required
def medicine_add(request):
    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid():
            medicine = form.save()
            messages.success(request, 'Medicine schedule saved successfully.')
            return redirect('medicine_list')
    else:
        form = MedicineForm()
        form.fields['elder'].queryset = ElderProfile.objects.filter(user=request.user)
    return render(request, 'medicines/medicine_form.html', {'form': form})


@login_required
def medicine_edit(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk, elder__user=request.user)
    if request.method == 'POST':
        form = MedicineForm(request.POST, instance=medicine)
        if form.is_valid():
            form.save()
            messages.success(request, 'Medicine schedule updated.')
            return redirect('medicine_list')
    else:
        form = MedicineForm(instance=medicine)
        form.fields['elder'].queryset = ElderProfile.objects.filter(user=request.user)
    return render(request, 'medicines/medicine_form.html', {'form': form})
