import httpx
import fastmcp # type: ignore

WEATHER_API_BASE = "https://api.open-meteo.com/v1/forecast"

mcp = fastmcp.FastMCP("weather-mcp-server")

def fetch_weather(params: dict) -> dict:
    """Call the Open-Meteo API and return the JSON response."""

    response= httpx.get(WEATHER_API_BASE,params=params, timeout=10)
    response.raise_for_status()
    return response.json()

@mcp.tool()
def get_current_weather(latitude: float, longitude: float) -> dict:
    """Get current weather data for a specific location."""

    data=fetch_weather({
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m,relative_humidity_2m,weather_code",
    })
    return data["current"]

@mcp.tool()
def get_weather_forcast(latitude: float, longitude: float, days: int = 7) -> dict:
    """Get hourly weather forecast for a specific location."""
    data= fetch_weather({
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
        "forcast_days": days,
    })

    return data["hourly"]

@mcp.tool
def get_weather_summary(latitude: float, longitude: float) -> dict:
    """Get a summary of current weather and today's forecast for a location."""
    data = fetch_weather({
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m,relative_humidity_2m,weather_code",
        "hourly": "temperature_2m",
        "forecast_days": 1,
    })
    current = data["current"]
    today_temps = data["hourly"]["temperature_2m"][:24]

    return {
        "current": {
            "temperature": f"{current['temperature_2m']}°C",
            "wind_speed": f"{current['wind_speed_10m']} km/h",
            "humidity": f"{current['relative_humidity_2m']}%",
            "weather_code": current["weather_code"],
        },
        "today": {
            "min_temperature": f"{min(today_temps)}°C",
            "max_temperature": f"{max(today_temps)}°C",
        },
        "location": {
            "latitude": data["latitude"],
            "longitude": data["longitude"],
            "timezone": data["timezone"],
        },
    }


if __name__=="__main__":
    mcp.run()