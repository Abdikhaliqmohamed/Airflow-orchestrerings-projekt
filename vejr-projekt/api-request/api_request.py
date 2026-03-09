import requests
api_key = "8fca0cc0907a4a37d9d870de07737a2d"
api = "http://api.weatherstack.com/current?access_key={api_key}&query=New York"


def fetch_data():
    print("henter vejr data fra weather api")
    try:
        response = requests.get(api)
        response.raise_for_status()
        print("api svare succefuld")
        return response.json()

    except requests.exception.Requestexeption as e:

        print(f"en fejl opstod: {e}")
        raise


#def test_fetch_data():
   # return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2026-02-05 16:15', 'localtime_epoch': 1770308100, 'utc_offset': '-5.0'}, 'current': {'observation_time': '09:15 PM', 'temperature': 0, 'weather_code': 113, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0001_sunny.png'], 'weather_descriptions': ['Sunny'], 'astro': {'sunrise': '07:02 AM', 'sunset': '05:19 PM', 'moonrise': '09:42 PM', 'moonset': '08:48 AM', 'moon_phase': 'Waning Gibbous', 'moon_illumination': 89}, 'air_quality': {'co': '530.85', 'no2': '80.95', 'o3': '0', 'so2': '15.05', 'pm2_5': '66.25', 'pm10': '67.65', 'us-epa-index': '4', 'gb-defra-index': '4'}, 'wind_speed': 4, 'wind_degree': 8, 'wind_dir': 'N', 'pressure': 1016, 'precip': 0, 'humidity': 41, 'cloudcover': 0, 'feelslike': -1, 'uv_index': 0, 'visibility': 16, 'is_day': 'yes'}}
