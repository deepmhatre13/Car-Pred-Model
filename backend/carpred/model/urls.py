from django.urls import path
from .views import PredictPrice

urlpatterns = [
  #  path('', HealthCheck.as_view(), name='home'),
    path('predict/', PredictPrice.as_view(), name='predict'),
]
