import requests
import os

from dotenv import load_dotenv
load_dotenv()


city_name = input("enter name of city :")

api_key= os.getenv("API_KEY")


url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric"

response = requests.get(url)
data = response.json()

if response.status_code == 404:
    print("city not found")
else:
    temperature = data["main"]["temp"]
    description = data["weather"][0]["description"]

    print("weather report")
    print(f"city = {city_name}")
    print(f"temperature = {temperature} degree celsius")
    print(f"description = {description}")