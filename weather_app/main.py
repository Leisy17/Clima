import sys
import json
from api import get_weather_by_city


def main():
    city = input("Ingresa el nombre de una ciudad: ").strip()
    if not city:
        print("Error: debes ingresar el nombre de una ciudad.")
        sys.exit(1)

    try:
        result = get_weather_by_city(city)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except ValueError as e:
        print(f"Error de ciudad: {e}", file=sys.stderr)
        sys.exit(1)
    except ConnectionError as e:
        print(f"Error de red: {e}", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as e:
        print(f"Error de API: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
