import requests

def get_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    cities = {
        "name": city
    }

    response = requests.get(url, params=cities)
    data = response.json()

    if "results" not in data:
        print("City not found!")
        return None, None, None

    city_name = data["results"][0]["name"]
    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]
    return latitude, longitude, city_name

def get_weather(latitude, longitude):
    if latitude is None:
        return None

    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "wind_speed_10m",
            "weather_code"
        ]}
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_response = requests.get(weather_url, params=weather_params)

    if weather_response.status_code == 200:
        return weather_response.json()
    
    print("Weather data could not be retrieved.")
    return None

def get_weather_description(weather_code):
    if weather_code == 0:
        return "Clear Sky"
    elif weather_code in [1, 2, 3]:
        return "Cloudy"
    elif weather_code in [45, 48]:
        return "Fog"
    elif weather_code in [51, 53, 55]:
        return "Drizzle"
    elif weather_code in [61, 63, 65]:
        return "Rain"
    elif weather_code in [71, 73, 75]:
        return "Snow"
    elif weather_code in [80, 81, 82]:
        return "Rain Showers"
    elif weather_code in [95, 96, 99]:
        return "Thunderstorm"
    else:
        return "Unknown!"
    
def display_weather(city_name, weather_data):
    if weather_data is not None:
        print(f"Weather for {city_name}")
        print("-" * 30)

        wd = weather_data["current"]

        temperature = wd["temperature_2m"]
        print(f"Temperature: {temperature} °C")

        humidity = wd["relative_humidity_2m"]
        print(f"Humidity: {humidity} %")

        wind_speed = wd["wind_speed_10m"]
        print(f"Wind Speed: {wind_speed} km/h")

        weather_code = wd["weather_code"]
        description = get_weather_description(weather_code)
        print(f"Weather: {description}")


city = input("Enter City: ")
latitude, longitude, city_name = get_coordinates(city)
weather_data = get_weather(latitude, longitude)
display_weather(city_name, weather_data)


