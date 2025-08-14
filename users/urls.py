from django.urls import path
from . import views  # Важно: относительный импорт

urlpatterns = [
    path('', views.profile, name='users'), # profile берет из users/views.py
    # Другие URL-маршруты для приложения users
]