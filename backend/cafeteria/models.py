from django.db import models
from django.contrib.auth.models import User

class AccessKey(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    key = models.CharField(max_length=255, unique=True)
    role = models.CharField(max_length=10, choices=[('admin', 'Admin'), ('staff', 'Staff'), ('user', 'User')])
    is_used = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.role.upper()}: {self.key} (Used: {self.is_used})"
