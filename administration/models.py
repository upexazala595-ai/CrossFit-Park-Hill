from django.db import models

class GymAnnouncement(models.Model):
    title = models.CharField(max_length=160)
    message = models.TextField()
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
