# Weather API

A simple Python weather application that retrieves current weather information for a city using public APIs.

## Features

- Search for a city by name
- Get the city's latitude and longitude
- Retrieve current weather data
- Display temperature, humidity, and wind speed
- Convert weather codes into readable descriptions
- Handle invalid cities and API request errors

## Technologies

- Python
- Requests
- Open-Meteo API
- Open-Meteo Geocoding API

## Installation

### 1. Clone the repository

bash git clone <your-repository-url> 

### 2. Navigate to the project directory

bash cd weather_api 

### 3. Install the required dependencies

bash pip install -r requirements.txt 

## Usage

Run the application with:

bash python main.py 

Enter a city name when prompted:

text Enter City: Mersin 

The application will display the current weather information:

text Weather for Mersin ------------------------------ Temperature: 30.6 °C Humidity: 55 % Wind Speed: 19.5 km/h Weather: Clear Sky 

## Project Structure

text weather_api/ ├── main.py ├── requirements.txt ├── README.md └── .gitignore 

## Future Improvements

- Add weather forecasts
- Add more detailed weather descriptions
- Improve the user interface
- Add support for multiple languages

## License

This project was created for learning and educational purposes.