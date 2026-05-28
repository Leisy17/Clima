import pytest
import requests
from unittest.mock import patch, Mock
from api import get_weather_by_city


GEOCODING_RESPONSE = {
    "results": [
        {
            "name": "Bogotá",
            "country": "Colombia",
            "latitude": 4.6097,
            "longitude": -74.0817
        }
    ]
}

WEATHER_RESPONSE = {
    "current_weather": {
        "temperature": 18.5,
        "windspeed": 10.2,
        "weathercode": 0
    }
}


@patch("api.requests.get")
def test_get_weather_success(mock_get):

    geo = Mock()
    geo.raise_for_status = Mock()
    geo.json.return_value = GEOCODING_RESPONSE

    weather = Mock()
    weather.raise_for_status = Mock()
    weather.json.return_value = WEATHER_RESPONSE

    mock_get.side_effect = [geo, weather]

    result = get_weather_by_city("Bogotá")

    assert result == {
        "ciudad": "Bogotá, Colombia",
        "temperatura_celsius": 18.5,
        "descripcion": "Cielo despejado"
    }


@patch("api.requests.get")
def test_city_not_found(mock_get):

    geo = Mock()
    geo.raise_for_status = Mock()
    geo.json.return_value = {"results": []}

    mock_get.return_value = geo

    with pytest.raises(ValueError):
        get_weather_by_city("FakeCity")


@patch("api.requests.get")
def test_missing_results_field(mock_get):

    geo = Mock()
    geo.raise_for_status = Mock()
    geo.json.return_value = {}

    mock_get.return_value = geo

    with pytest.raises(ValueError):
        get_weather_by_city("Bogotá")


@patch("api.requests.get")
def test_timeout_error(mock_get):

    mock_get.side_effect = requests.Timeout

    with pytest.raises(ConnectionError):
        get_weather_by_city("Bogotá")


@patch("api.requests.get")
def test_http_error(mock_get):

    geo = Mock()
    geo.raise_for_status.side_effect = requests.HTTPError("error")

    mock_get.return_value = geo

    with pytest.raises(RuntimeError):
        get_weather_by_city("Bogotá")


@patch("api.requests.get")
def test_invalid_json(mock_get):

    geo = Mock()
    geo.raise_for_status = Mock()
    geo.json.side_effect = ValueError("Invalid JSON")

    mock_get.return_value = geo

    with pytest.raises(RuntimeError):
        get_weather_by_city("Bogotá")


@patch("api.requests.get")
def test_missing_coordinates(mock_get):

    geo = Mock()
    geo.raise_for_status = Mock()
    geo.json.return_value = {
        "results": [
            {"name": "Bogotá"}   # sin coords
        ]
    }

    mock_get.return_value = geo

    with pytest.raises(RuntimeError):
        get_weather_by_city("Bogotá")


@patch("api.requests.get")
def test_unicode_city(mock_get):

    geo = Mock()
    geo.raise_for_status = Mock()
    geo.json.return_value = {
        "results": [
            {
                "name": "São Paulo",
                "country": "Brasil",
                "latitude": -23.5505,
                "longitude": -46.6333
            }
        ]
    }

    weather = Mock()
    weather.raise_for_status = Mock()
    weather.json.return_value = WEATHER_RESPONSE

    mock_get.side_effect = [geo, weather]

    result = get_weather_by_city("São Paulo")

    assert result["ciudad"] == "São Paulo, Brasil"
    assert result["temperatura_celsius"] == 18.5
    assert result["descripcion"] == "Cielo despejado"