"""
Weather CLI App
A simple command-line tool to check real-time weather for any city.
Uses the OpenWeatherMap API (https://openweathermap.org/api).

Before running:
1. Sign up at https://openweathermap.org/ and get a free API key.
2. Paste your key into the API_KEY variable below.
"""

import requests

API_KEY = "905fe9576aaf8a2a802b1d7bd5023998"  
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    # Build the request parameters
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"   # get temperature in Celsius
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        # OpenWeatherMap returns cod as 200 for success
        if str(data.get("cod")) != "200":
            print("Error:", data.get("message", "City not found."))
            return

        # Extract the fields we need
        city_name = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        condition = data["weather"][0]["description"]

        # Display the result
        print("\n----- Weather Report -----")
        print(f"City        : {city_name}, {country}")
        print(f"Temperature : {temperature}°C")
        print(f"Condition   : {condition}")
        print(f"Humidity    : {humidity}%")
        print(f"Wind Speed  : {wind_speed} m/s")
        print("---------------------------\n")

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection. Please check your network.")
    except requests.exceptions.Timeout:
        print("Error: The request timed out. Please try again.")
    except Exception as e:
        print("Something went wrong:", e)


def main():
    print("=== Simple Weather CLI App ===")
    while True:
        city = input("Enter city name (or type 'exit' to quit): ")

        if city.lower() == "exit":
            print("Goodbye!")
            break

        if city.strip() == "":
            print("Please enter a valid city name.")
            continue

        get_weather(city)


if __name__ == "__main__":
    main()
