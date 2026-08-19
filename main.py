import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY=os.getenv("OPENWEATHER_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

unit_var = "metric"

def get_weather(city):
    params = {
        "q":city,
        "appid":API_KEY,
        "units":unit_var
    }

    response=requests.get(BASE_URL,params=params)
    data=response.json()

    if response.status_code==200:
        print(f"\nWeather in {city}:")
        print(f"Temperature: {data['main']['temp']}°C")
        print(f"Humidity: {data['main']['humidity']}%")
        print(f"Feels like: {data['main']['feels_like']}°C")
        print(f"Weather conditions: {data['weather'][0]['description']}")
    else:
        print(data['cod'],data['message'])

city=input("Enter city name: ")
get_weather(city)


