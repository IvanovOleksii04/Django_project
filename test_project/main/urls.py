from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='home'),
    path('about', views.about, name='about'),
    path('roulette', views.roulette, name='roulette'),
    path('update_streak', views.update_streak, name='update_streak'),

]