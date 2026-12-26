from django.conf import settings
from django.db import models

class MemberProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="member_profile")
    phone = models.CharField(max_length=30, blank=True)
    emergency_contact = models.CharField(max_length=120, blank=True)
    joined_on = models.DateField(auto_now_add=True)
    def __str__(self): return self.user.get_full_name() or self.user.username
