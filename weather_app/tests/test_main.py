import pytest
from unittest.mock import patch
from main import main

@patch("builtins.input", return_value=" ")
def test_main_empty_input(mock_input, capsys):

    with pytest.raises(SystemExit) as exc:
        main()

    captured = capsys.readouterr()

    assert exc.value.code == 1
    assert "debes ingresar" in captured.out

@patch("builtins.input", return_value="CiudadFake")
@patch("main.get_weather_by_city")
def test_main_value_error(mock_weather, mock_input, capsys):

    mock_weather.side_effect = ValueError("Ciudad no encontrada")

    with pytest.raises(SystemExit):
        main()

    captured = capsys.readouterr()

    assert "Ciudad no encontrada" in captured.err

@patch("builtins.input", return_value="Bogotá")
@patch("main.get_weather_by_city")
def test_main_success(mock_weather, mock_input, capsys):

    mock_weather.return_value = {
        "current_weather": {
            "temperature": 18
        }
    }

    main()

    captured = capsys.readouterr()

    assert '"temperature": 18' in captured.out