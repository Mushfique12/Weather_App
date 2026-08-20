# Weather App

A Flask web application that retrieves current weather conditions from the
OpenWeatherMap API and displays them for a city entered by the user.

## Features

- Search for current weather by city
- Displays temperature, feels-like temperature, and conditions
- Uses metric units
- Shows a friendly error page when a city cannot be found
- Serves the application with Waitress
- Includes a command-line mode in `weather.py`

## Tech Stack

- Python
- Flask
- Jinja2
- Requests
- OpenWeatherMap API
- Waitress

## Project Structure

```text
Weather App/
├── server.py                  # Flask application and web routes
├── weather.py                 # OpenWeatherMap API integration
├── requirements.txt           # Python dependencies
├── templates/
│   ├── index.html              # Search page
│   ├── weather.html            # Weather results page
│   └── city_not_found.html     # Invalid-city page
├── static/styles/style.css     # Application styles
└── .env                       # Local API configuration
```

## Setup

### 1. Create and activate a virtual environment

From the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Configure the OpenWeatherMap API

Create a `.env` file in the project root:

```env
API_KEY=your_openweathermap_api_key
```

You can obtain an API key from
[OpenWeatherMap](https://openweathermap.org/api).

Do not commit `.env` or expose your API key publicly.

## Running the Web App

Start the application with:

```powershell
python server.py
```

The app is served on:

```text
http://127.0.0.1:8000
```

Open the root page and enter a city name:

```text
http://127.0.0.1:8000/
```

You can also request weather directly:

```text
http://127.0.0.1:8000/weather?city=Montreal
```

## Command-Line Usage

The API helper can also be run directly:

```powershell
python weather.py
```

Enter a city name when prompted to print the API response.

## Notes

- Empty or whitespace-only city input defaults to Montreal.
- Weather data is requested in Celsius using metric units.
- `server.py` uses Waitress on port `8000`, making it suitable for a simple
  non-development local deployment.
