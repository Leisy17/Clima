import requests
from models import Location

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
REQUEST_TIMEOUT = 10

WMO_DESCRIPTIONS = {
    0: "Cielo despejado",
    1: "Principalmente despejado",
    2: "Parcialmente nublado",
    3: "Nublado",
    45: "Niebla",
    48: "Niebla con escarcha",
    51: "Llovizna ligera",
    53: "Llovizna moderada",
    55: "Llovizna densa",
    61: "Lluvia ligera",
    63: "Lluvia moderada",
    65: "Lluvia intensa",
    71: "Nieve ligera",
    73: "Nieve moderada",
    75: "Nieve intensa",
    80: "Chubascos ligeros",
    81: "Chubascos moderados",
    82: "Chubascos violentos",
    95: "Tormenta",
    96: "Tormenta con granizo ligero",
    99: "Tormenta con granizo intenso",
}


def get_weather_by_city(city_name: str) -> dict:
    if not city_name or not city_name.strip():
        raise ValueError("El nombre de la ciudad no puede estar vacío.")

    city_name = city_name.strip()

    # -------------------------
    # GEOLOCALIZACIÓN
    # -------------------------
    try:
        geo_response = requests.get(
            GEOCODING_URL,
            params={"name": city_name, "count": 1, "language": "es"},
            timeout=REQUEST_TIMEOUT,
        )
        geo_response.raise_for_status()
    except requests.exceptions.ConnectionError as e:
        raise ConnectionError("Error de red geocoding") from e
    except requests.exceptions.Timeout:
        raise ConnectionError("Timeout geocoding")
    except requests.exceptions.HTTPError as e:
        raise RuntimeError("HTTP error geocoding") from e

    try:
        geo_data = geo_response.json()
    except ValueError as e:
        raise RuntimeError("JSON inválido en geocodificación") from e

    results = geo_data.get("results")
    if not results:
        raise ValueError(f"No se encontró la ciudad '{city_name}'.")

    result = results[0]

    latitude = result.get("latitude")
    longitude = result.get("longitude")

    if latitude is None or longitude is None:
        raise RuntimeError("Coordenadas incompletas en geocodificación")

    location = Location(
        name=result["name"],
        country=result.get("country", "Desconocido"),
        latitude=latitude,
        longitude=longitude,
    )

    # -------------------------
    # CLIMA
    # -------------------------
    try:
        weather_response = requests.get(
            WEATHER_URL,
            params={
                "latitude": location.latitude,
                "longitude": location.longitude,
                "current_weather": True,
            },
            timeout=REQUEST_TIMEOUT,
        )
        weather_response.raise_for_status()
    except requests.exceptions.ConnectionError as e:
        raise ConnectionError("Error de red weather") from e
    except requests.exceptions.Timeout:
        raise ConnectionError("Timeout weather")
    except requests.exceptions.HTTPError as e:
        raise RuntimeError("HTTP error weather") from e

    try:
        weather_json = weather_response.json()
    except ValueError as e:
        raise RuntimeError("JSON inválido en clima") from e

    current = weather_json.get("current_weather")
    if not current:
        raise RuntimeError("Falta current_weather")

    temperature = current.get("temperature")
    weathercode = current.get("weathercode", -1)

    if temperature is None:
        raise RuntimeError("Datos incompletos del clima")

    description = WMO_DESCRIPTIONS.get(weathercode, "Desconocido")

    windspeed = current.get("windspeed", 0)

    return {
        "ciudad": f"{location.name}, {location.country}",
        "temperatura_celsius": temperature,
        "velocidad_viento": windspeed,
        "descripcion": description,
    }