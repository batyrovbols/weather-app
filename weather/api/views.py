import os
import logging
import base64
import json
import requests

from django.shortcuts import render
from django.views import View
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

WEATHER_API_KEY = os.environ.get("WEATHER_API_KEY")
GOOGLE_SPEECH_API_KEY = os.environ.get("GOOGLE_SPEECH_API_KEY")


@method_decorator(csrf_exempt, name='dispatch')
class AudioRecognitionView(View):
    def post(self, request):
        audio_file = request.FILES.get('audio')
        if not audio_file:
            return JsonResponse({'error': 'No audio uploaded'}, status=400)

        content = audio_file.read()
        logging.info(f"Received file: {audio_file.name}, size: {len(content)} bytes")

        try:
            audio_base64 = base64.b64encode(content).decode('utf-8')
            url = f"https://speech.googleapis.com/v1/speech:recognize?key={GOOGLE_SPEECH_API_KEY}"

            request_data = {
                "config": {
                    "encoding": "WEBM_OPUS",
                    "sampleRateHertz": 48000,
                    "languageCode": "ru-RU"
                },
                "audio": {
                    "content": audio_base64
                }
            }

            response = requests.post(url, data=json.dumps(request_data), headers={
                'Content-Type': 'application/json'
            })

            if response.status_code == 200:
                response_data = response.json()
                transcripts = [
                    r.get('alternatives', [{}])[0].get('transcript', '')
                    for r in response_data.get('results', [])
                ]
                transcript = ' '.join(transcripts).strip()
                return JsonResponse({'transcript': transcript or '[empty]'})
            else:
                logging.error(f"API error: {response.text}")
                return JsonResponse({'error': response.text}, status=500)

        except Exception as e:
            logging.exception("Speech recognition error")
            return JsonResponse({'error': str(e)}, status=500)


class WeatherView(View):
    def get(self, request):
        city = request.GET.get('city', 'Bishkek')
        try:
            response = requests.get("https://api.weatherapi.com/v1/forecast.json", params={
                "key": WEATHER_API_KEY,
                "q": city,
                "days": 14,
                "lang": "ru"
            })
            response.raise_for_status()
            data = response.json()

            if "error" in data:
                raise ValueError("Город не найден.")

            return render(request, "weather.html", {
                "current": data,
                "forecast_days": data['forecast']['forecastday'],
                "error": None,
            })

        except ValueError as ve:
            return render(request, "weather.html", {
                "current": None,
                "forecast_days": None,
                "error": f"Ошибка: {str(ve)}",
            })
        except Exception as e:
            return render(request, "weather.html", {
                "current": None,
                "forecast_days": None,
                "error": f"Ошибка при получении данных о погоде: {str(e)}",
            })


class WeatherPartialView(View):
    def get(self, request):
        city = request.GET.get('city', 'Bishkek')
        try:
            response = requests.get("https://api.weatherapi.com/v1/forecast.json", params={
                "key": WEATHER_API_KEY,
                "q": city,
                "days": 14,
                "lang": "ru"
            })
            response.raise_for_status()
            data = response.json()

            if "error" in data:
                raise ValueError("Город не найден.")

            return render(request, "partials/weather_card.html", {
                "current": data,
                "forecast_days": data['forecast']['forecastday'],
            })

        except Exception:
            return render(request, "partials/weather_card.html", {
                "current": None,
                "forecast_days": None,
            })


class CitySearchView(View):
    def get(self, request):
        query = request.GET.get('q', '')
        if query:
            url = f"http://api.weatherapi.com/v1/search.json?key={WEATHER_API_KEY}&q={query}"
            response = requests.get(url)
            if response.status_code == 200:
                return JsonResponse(response.json(), safe=False)
        return JsonResponse([], safe=False)
