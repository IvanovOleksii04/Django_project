from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Streak(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, unique=True)  # Використовуємо OneToOne
    last_click_date = models.DateTimeField(default=timezone.now)
    current_streak = models.PositiveIntegerField(default=0)
    max_streak = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.user.username}: {self.current_streak} днів (рекорд: {self.max_streak})"

