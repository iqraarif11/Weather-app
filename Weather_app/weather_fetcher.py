#weather_fecther.py
import requests

def get_weather(city, api_key):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        weather = data['weather'][0]['description']
        temperature = data['main']['temp']
        result = f"Weather in {city}: {weather}, {temperature}°C"
        return result
    else:
        return "Failed to retrieve weather data. Check your API key or city name ."