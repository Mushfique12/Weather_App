from dotenv import load_dotenv
from pprint import pprint
import os
import requests


load_dotenv()

def get_current_weather(city="New York"):
    request_url = f"https://api.openweathermap.org/data/2.5/weather?appid={os.getenv('API_KEY')}&q={city}&units=metric"
    # print(request_url)

    weather_data = requests.get(request_url).json()
    # pprint(weather_data)
    # print(f'\nCurrent weather for {weather_data["name"]}')
    # print(f'\nThe temp is {weather_data["main"]["temp"]}')
    # print(f'\nFeels like {weather_data["main"]["feels_like"]} and {weather_data["weather"][0]["description"]}.')

    return weather_data

if __name__ == "__main__":
    print('\n*** Get Current Weather Conditions ***\n')
    
    city = input("\nPlease enter a city name:\n")

    # Check for empty strings or string with only spaces
    if not bool(city.strip()):
        city = "Montreal"

    weather_data = get_current_weather(city)

    print('\n')
    pprint(weather_data)