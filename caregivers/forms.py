from django import forms
from .models import CaregiverProfile


class CaregiverProfileForm(forms.ModelForm):
    class Meta:
        model = CaregiverProfile
        fields = ['experience', 'skills', 'price_per_day', 'availability', 'bio']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }


class CaregiverSearchForm(forms.Form):
    experience = forms.IntegerField(required=False, min_value=0, label='Experience (years)')
    skills = forms.CharField(required=False, label='Skills')
    availability = forms.CharField(required=False, label='Availability')
