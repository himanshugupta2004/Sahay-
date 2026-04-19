from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class CaregiverProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='caregiver_profile')
    experience = models.PositiveSmallIntegerField(default=0)
    skills = models.CharField(max_length=255, blank=True)
    price_per_day = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    availability = models.CharField(max_length=255, blank=True)
    bio = models.TextField(blank=True)
    verified = models.BooleanField(default=False)
    rating = models.FloatField(default=0.0, validators=[MinValueValidator(0.0), MaxValueValidator(5.0)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.get_full_name() or self.user.username} ({self.skills})'

    def is_active_caregiver(self):
        return self.verified
