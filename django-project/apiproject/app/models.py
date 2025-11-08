from django.db import models
import uuid
from datetime import timedelta
from django.utils.timezone import now

def default_expiry():
    return now() + timedelta(days=30)

class APIKey(models.Model):
    key = models.CharField(max_length=100, unique=True, default=uuid.uuid4)
    user = models.CharField(max_length=50)
    active = models.BooleanField(default=True)
    expiry = models.DateTimeField(default=default_expiry)  # ✅ use function, not lambda

    def __str__(self):
        return f"{self.user} - {self.key}"
