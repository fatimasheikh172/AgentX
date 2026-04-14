import requests

def get_weather(city: str) -> str:
    """
    Open-Meteo API se weather info leta hai — completely free, no key needed.
    """
    try:
        # Step 1: City ko coordinates mein convert karo
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_resp = requests.get(geo_url, params={"name": city, "count": 1}, timeout=10)
        geo_data = geo_resp.json()

        if not geo_data.get("results"):
            return f"❌ City '{city}' nahi mili. Sahi naam likho."

        location = geo_data["results"][0]
        lat = location["latitude"]
        lon = location["longitude"]
        name = location["name"]
        country = location.get("country", "")

        # Step 2: Weather data lo
        weather_url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "current_weather": True,
            "hourly": "relative_humidity_2m",
        }
        w_resp = requests.get(weather_url, params=params, timeout=10)
        w_data = w_resp.json()
        current = w_data["current_weather"]

        temp = current["temperature"]
        wind = current["windspeed"]
        code = current["weathercode"]

        # Weather code to description
        weather_desc = {
            0: "☀️ Clear sky",
            1: "🌤️ Mainly clear",
            2: "⛅ Partly cloudy",
            3: "☁️ Overcast",
            45: "🌫️ Foggy",
            61: "🌧️ Light rain",
            63: "🌧️ Moderate rain",
            65: "🌧️ Heavy rain",
            80: "🌦️ Rain showers",
            95: "⛈️ Thunderstorm",
        }.get(code, f"Code {code}")

        return (
            f"🌍 Weather in {name}, {country}:\n"
            f"  🌡️ Temperature: {temp}°C\n"
            f"  💨 Wind Speed: {wind} km/h\n"
            f"  🌤️ Condition: {weather_desc}"
        )

    except Exception as ex:
        return f"❌ Weather Error: {str(ex)}"