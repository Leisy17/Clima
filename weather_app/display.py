from models import WeatherData

# WMO Weather Code descriptions (subset)
WEATHER_DESCRIPTIONS = {
    0: "Cielo despejado",
    1: "Principalmente despejado",
    2: "Parcialmente nublado",
    3: "Nublado",
    45: "Niebla",
    48: "Niebla con escarcha",
    51: "Llovizna ligera",
    61: "Lluvia ligera",
    63: "Lluvia moderada",
    65: "Lluvia intensa",
    80: "Chubascos ligeros",
    81: "Chubascos moderados",
    95: "Tormenta",
}


def show_weather(data: WeatherData) -> None:
    description = WEATHER_DESCRIPTIONS.get(data.weathercode, "Condición desconocida")

    print("\n" + "=" * 40)
    print(f"  Clima en {data.location.name}, {data.location.country}")
    print("=" * 40)
    print(f"  Temperatura  : {data.temperature}°C")
    print(f"  Viento       : {data.windspeed} km/h")
    print(f"  Condición    : {description}")
    print("=" * 40 + "\n")
