# Weather API

A simple Python command-line application that retrieves current weather information for a city using public APIs.

## Features

- Search for a city by name
- Retrieve the city's latitude and longitude
- Get current weather data
- Display temperature, humidity, and wind speed
- Convert weather codes into readable descriptions
- Handle invalid city names and API errors
- Clean and modular Python structure

## Technologies

- Python 3
- Requests
- Open-Meteo API
- Geocoding API

## Project Structure

```text
weather_api/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/alperensnycl/weather_api.git
```

### 2. Navigate to the project directory

```bash
cd weather_api
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run the application with:

```bash
python3 main.py
```

Enter the name of a city when prompted.

The application retrieves the city's coordinates and displays the current weather information.

## Example

```text
Enter city name: Istanbul

Weather in Istanbul
Temperature: 24.5°C
Humidity: 65%
Wind Speed: 12.3 km/h
Condition: Clear sky
```

## API

This project uses the [Open-Meteo API](https://open-meteo.com/) for weather and geocoding data.

No API key is required.

## Error Handling

The application handles common errors such as:

- Invalid city names
- Network connection problems
- API request failures
- Invalid API responses

## Future Improvements

- Add a graphical user interface
- Add weather forecasts for upcoming days
- Add support for multiple cities
- Add weather icons
- Improve user input validation

## License

This project is open source and available under the MIT License.
