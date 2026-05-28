import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask, jsonify, request, send_from_directory
from api import get_weather_by_city

app = Flask(__name__, static_folder="static", static_url_path="")


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/api/weather")
def weather():
    city = request.args.get("city", "").strip()
    if not city:
        return jsonify({"error": "Debes ingresar el nombre de una ciudad."}), 400

    try:
        data = get_weather_by_city(city)
        return jsonify(data)
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except ConnectionError as e:
        return jsonify({"error": f"Error de red: {e}"}), 503
    except RuntimeError as e:
        return jsonify({"error": f"Error de API: {e}"}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
