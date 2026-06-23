from django.urls import path
from api.views import (
    AudioRecognitionView,
    WeatherView,
    CitySearchView,
    WeatherPartialView,
)

urlpatterns = [
    path('', WeatherView.as_view(), name='home'),
    path('recognize/', AudioRecognitionView.as_view(), name='recognize_audio'),
    path('weather/', WeatherView.as_view(), name='weather'),
    path('weather/partial/', WeatherPartialView.as_view(), name='weather_partial'),
    path('search/', CitySearchView.as_view(), name='search_city'),
]
