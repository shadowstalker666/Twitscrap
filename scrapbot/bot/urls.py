from django.urls import path
from .views import USDRateView

urlpatterns = [
    path('api/usd/', USDRateView.as_view(), name='usd-rate'),
]
