from django.conf import settings
from django.db import models

class AttendanceRecord(models.Model):
    member = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    check_in = models.DateTimeField(auto_now_add=True)
    note = models.CharField(max_length=255, blank=True)
    def __str__(self): return f"{self.member} – {self.check_in:%Y-%m-%d %H:%M}"
