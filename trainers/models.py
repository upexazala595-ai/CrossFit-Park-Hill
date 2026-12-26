from django.db import models

class TrainerProfile(models.Model):
    name = models.CharField(max_length=150)
    bio = models.TextField(blank=True)
    specialties = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)
    def __str__(self): return self.name
