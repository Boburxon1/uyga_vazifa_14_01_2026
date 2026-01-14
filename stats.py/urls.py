
from django.urls import path
from .views import UserStatsView

urlpatterns = [
    path('users/', UserStatsView.as_view()),
]
