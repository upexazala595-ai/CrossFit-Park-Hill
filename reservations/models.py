from django.conf import settings
from django.db import models

class Reservation(models.Model):
    member = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    gym_class = models.ForeignKey("classes.GymClass", on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default="booked", choices=[("booked","Booked"),("cancelled","Cancelled")])
    class Meta: unique_together = ("member", "gym_class")
    def __str__(self): return f"{self.member} – {self.gym_class}"
