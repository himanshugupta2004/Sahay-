from django import forms
from .models import ElderProfile, Medicine


class ElderProfileForm(forms.ModelForm):
    class Meta:
        model = ElderProfile
        fields = ['name', 'age', 'medical_condition', 'notes']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 3}),
        }


class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = ['elder', 'name', 'dosage', 'time', 'instructions', 'active']
        widgets = {
            'time': forms.TimeInput(format='%H:%M', attrs={'type': 'time'}),
            'instructions': forms.Textarea(attrs={'rows': 3}),
        }
