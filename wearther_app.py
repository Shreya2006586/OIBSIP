import requests
import os
from dotenv import load_dotenv
load_dotenv() 
API_KEY = os.getenv("API_Key")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

city = input("Enter city name: ")

url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

if data["cod"] == 200:
    main = data["main"]
    weather = data["weather"][0]
    temperature = main["temp"]
    humidity = main["humidity"]
    description = weather["description"]

    print(f"\nWeather in {city.title()}:")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {description.capitalize()}")
else:
    print("City not found. Please check the name and try again.")

