from dataclasses import dataclass


@dataclass
class Location:
    name: str
    country: str
    latitude: float
    longitude: float


@dataclass
class WeatherData:
    location: Location
    temperature: float
    windspeed: float
    weathercode: int
