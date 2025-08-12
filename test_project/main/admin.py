from django.contrib import admin
from .models import Streak


@admin.register(Streak)
class StreakAdmin(admin.ModelAdmin):
    list_display = ('user', 'current_streak', 'max_streak', 'last_click_date')
    list_filter = ('last_click_date',)
    search_fields = ('user__username',)
    date_hierarchy = 'last_click_date'

