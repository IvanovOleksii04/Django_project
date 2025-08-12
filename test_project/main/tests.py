from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from django.contrib.messages import get_messages
from .models import Streak


class StreakTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='test_user', password='12345')
        self.client = Client()
        self.client.force_login(self.user)
        self.url = '/update_streak'

    def test_first_click_creates_streak(self):
        response = self.client.post(self.url)

        # Перевіряємо створення запису
        streak = Streak.objects.get(user=self.user)
        self.assertEqual(streak.current_streak, 1)
        self.assertEqual(streak.max_streak, 1)

        # Перевіряємо повідомлення
        messages = list(get_messages(response.wsgi_request))
        self.assertEqual(str(messages[0]), "🎉 Вітаємо з першим днем серії!")

    def test_same_day_click(self):
        # Перший клік
        self.client.post(self.url)

        # Другий клік того ж дня
        response = self.client.post(self.url)

        streak = Streak.objects.get(user=self.user)
        self.assertEqual(streak.current_streak, 1)

        messages = list(get_messages(response.wsgi_request))
        self.assertEqual(str(messages[1]), "ℹ️ Ви вже відзначили сьогодні роботу!")

    def test_next_day_click(self):
        # Перший клік
        self.client.post(self.url)

        # Маніпулюємо часом останнього кліку (24 години тому)
        streak = Streak.objects.get(user=self.user)
        streak.last_click_date = timezone.now() - timedelta(hours=24)
        streak.save()

        # Клік "сьогодні"
        response = self.client.post(self.url)

        streak.refresh_from_db()
        self.assertEqual(streak.current_streak, 2)

        messages = list(get_messages(response.wsgi_request))
        self.assertIn("🔥 Серія продовжена!", str(messages[1]))

    def test_36_hours_click(self):
        # Перший клік
        self.client.post(self.url)

        # Маніпулюємо часом (36 годин тому)
        streak = Streak.objects.get(user=self.user)
        streak.last_click_date = timezone.now() - timedelta(hours=36)
        streak.save()

        # Клік "сьогодні"
        response = self.client.post(self.url)

        streak.refresh_from_db()
        self.assertEqual(streak.current_streak, 2)

        # Перевіряємо обидва повідомлення
        messages = [str(m) for m in get_messages(response.wsgi_request)]
        self.assertIn("🔥 Серія продовжена!", messages)
        self.assertIn("⚠️ Увага! Ваша серія скоро закінчиться!", messages)

    def test_2_days_break(self):
        # Перший клік
        self.client.post(self.url)

        # Маніпулюємо часом (48+ годин тому)
        streak = Streak.objects.get(user=self.user)
        streak.last_click_date = timezone.now() - timedelta(days=2, hours=1)
        streak.current_streak = 5  # Була довга серія
        streak.save()

        # Клік "сьогодні"
        response = self.client.post(self.url)

        streak.refresh_from_db()
        self.assertEqual(streak.current_streak, 1)  # Серія скинулась

        messages = list(get_messages(response.wsgi_request))
        self.assertEqual(str(messages[1]), "⏳ Серія перервалася. Починаємо знову!")

    def test_max_streak_recording(self):
        # Симулюємо серію з 5 днів
        for i in range(5):
            # Кожен клік через 24 години
            streak, _ = Streak.objects.get_or_create(user=self.user)
            streak.last_click_date = timezone.now() - timedelta(days=5 - i)
            streak.current_streak = i + 1
            streak.max_streak = i + 1
            streak.save()
            self.client.post(self.url)

        # Перевіряємо рекорд
        streak = Streak.objects.get(user=self.user)
        self.assertEqual(streak.max_streak, 5)

        # Серія переривається
        streak.last_click_date = timezone.now() - timedelta(days=2)
        streak.save()
        self.client.post(self.url)

        # Максимальна серія має залишитись
        streak.refresh_from_db()
        self.assertEqual(streak.current_streak, 1)
        self.assertEqual(streak.max_streak, 5)