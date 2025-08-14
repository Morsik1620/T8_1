from django.urls import path
from . import views  # Важно: относительный импорт

urlpatterns = [
    path('place_profile', views.profile, name='place_profile'), # profile берет из users/views.py
    # Другие URL-маршруты для приложения users
]