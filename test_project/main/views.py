from django.utils import timezone
from django.contrib.auth.decorators import login_required
from .models import Streak
from datetime import timedelta
from django.utils import timezone
from django.shortcuts import render, redirect
from django.contrib import messages


def index(request):
    return render(request, 'main/index.html')

def about(request):
    return render(request, 'main/about.html')

def roulette(request):
    return render(request, 'main/roulette.html')


@login_required
def update_streak(request):
    # Отримуємо поточний час у часовому поясі користувача
    now = timezone.localtime(timezone.now())
    today = now.date()

    # Отримуємо або створюємо запис серії для користувача
    streak, created = Streak.objects.get_or_create(user=request.user)

    if created:
        # Новий користувач - починаємо серію
        streak.last_click_date = now
        streak.current_streak = 1
        streak.max_streak = 1
        streak.save()
        messages.success(request, "🎉 Вітаємо з першим днем серії!", extra_tags='toast')
        return redirect('home')

    # Отримуємо час останнього кліку
    last_click = timezone.localtime(streak.last_click_date)
    last_click_date = last_click.date()

    # Розраховуємо різницю в часі
    time_since_last_click = now - last_click
    hours_since_last_click = time_since_last_click.total_seconds() / 3600
    days_since_last_click = (today - last_click_date).days

    if days_since_last_click == 0:
        # Користувач вже клікав сьогодні
        messages.info(request, "ℹ️ Ви вже відзначили сьогодні роботу!", extra_tags='toast')
    elif days_since_last_click == 1 and hours_since_last_click < 36:
        # Продовження серії (менше 36 годин)
        streak.current_streak += 1
        streak.max_streak = max(streak.max_streak, streak.current_streak)
        streak.last_click_date = now
        streak.save()
        messages.success(request, f"🔥 Серія продовжена! Вже {streak.current_streak} днів!", extra_tags='toast')
    elif days_since_last_click == 1 and hours_since_last_click >= 36:
        # Продовження серії з попередженням (36+ годин)
        streak.current_streak += 1
        streak.max_streak = max(streak.max_streak, streak.current_streak)
        streak.last_click_date = now
        streak.save()
        messages.success(request, f"🔥 Серія продовжена! Вже {streak.current_streak} днів!", extra_tags='toast')
        messages.warning(request, "⚠️ Увага! Ваша серія скоро закінчиться!", extra_tags='toast')
    else:
        # Серія перервалася (2+ дні)
        streak.current_streak = 1
        streak.last_click_date = now
        streak.save()
        messages.warning(request, "⏳ Серія перервалася. Починаємо знову!", extra_tags='toast')

    return redirect('home')