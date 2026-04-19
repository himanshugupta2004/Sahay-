from django.conf import settings
from django.db import models


class ElderProfile(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='elders')
    name = models.CharField(max_length=150)
    age = models.PositiveSmallIntegerField()
    medical_condition = models.CharField(max_length=255, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} ({self.age})'


class Medicine(models.Model):
    elder = models.ForeignKey(ElderProfile, on_delete=models.CASCADE, related_name='medicines')
    name = models.CharField(max_length=150)
    dosage = models.CharField(max_length=100)
    time = models.TimeField()
    instructions = models.TextField(blank=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.name} for {self.elder.name}'
