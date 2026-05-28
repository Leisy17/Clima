# Resumen del Proyecto de la Aplicación del Clima

## Qué Hace Mi Aplicación

Mi aplicación del clima permite a los usuarios consultar el clima actual de cualquier ciudad que ingresen. Cuando el usuario escribe el nombre de una ciudad y hace clic en el botón **"Obtener Clima"**, la app utiliza la API de Geocodificación de Open-Meteo para encontrar las coordenadas de ubicación de esa ciudad. Luego, envía esas coordenadas a la API de Pronóstico del Clima (Weather Forecast API) de Open-Meteo para obtener los datos del clima actual. La app muestra la temperatura, la velocidad del viento y una breve descripción de las condiciones climáticas en un formato claro y amigable.

---

## Características de la Aplicación (con Capturas de Pantalla)

Mi aplicación del clima incluye las siguientes características:

- Una barra de búsqueda para ingresar el nombre de una ciudad
- Un botón para obtener (fetch) información del clima
- Un área de visualización que muestra:
  - Temperatura en grados Celsius
  - Velocidad del viento en km/h
  - Un resumen breve como "Nublado" o "Despejado"
  - Icono visual según la condición climática
- Soporte para visualizar el clima en múltiples ciudades al mismo tiempo
- Mensaje automático cuando no se puede encontrar la ciudad o no se pueden recuperar los datos

### Captura de Pantalla 1: Vista inicial de la aplicación

![Vista inicial de la aplicación](assets/4.jpeg)

### Captura de Pantalla 2: Ciudad ingresada – "Bogotá" con resultado

![Resultado Bogotá - Temperatura 18.6°C, Llovizna ligera](assets/1.jpeg)

### Captura de Pantalla 3: Animación de carga al buscar "Barranquilla"

![Carga de Barranquilla con Bogotá ya visible](assets/2.jpeg)

### Captura de Pantalla 4: Múltiples ciudades – Barranquilla y Bogotá

![Barranquilla 35.7°C Nublado y Bogotá 18.6°C Llovizna ligera](assets/3.jpeg)

---

## Cómo Ejecutar la Aplicación

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Iniciar el servidor
cd weather_app
python server.py

# 3. Abrir en el navegador
# http://localhost:5000
```

---

## Estructura del Proyecto

```
weather-app/
├── requirements.txt
├── README.md
├── assets/
│   ├── 1.jpeg
│   ├── 2.jpeg
│   ├── 3.jpeg
│   └── 4.jpeg
└── weather_app/
    ├── api.py          # Lógica de llamadas a Open-Meteo
    ├── models.py       # Modelos de datos (Location, WeatherData)
    ├── display.py      # Visualización en consola
    ├── main.py         # Entrada CLI
    ├── server.py       # Servidor Flask (backend + frontend)
    ├── static/
    │   ├── index.html  # Interfaz de usuario
    │   ├── style.css   # Estilos
    │   └── app.js      # Lógica del frontend
    └── tests/
        ├── test_api.py
        └── test_main.py
```

---

## Cómo Usé la IA

Utilicé la IA para apoyar mi proceso de codificación. Me ayudó a entender cómo organizar los pasos de mi aplicación, como obtener primero la ubicación y luego consultar los datos del clima. La IA también me ayudó a escribir funciones más simples, limpiar mi código y redactar comentarios claros. Me aseguré de leer y comprender cada sugerencia y solo utilicé el código que entendí completamente.

---

## Lo Que Aprendí y Lo Que Fue un Desafío

Aprendí a trabajar con APIs y a escribir código en JavaScript que responde a las acciones del usuario. Fue un reto coordinar varios pasos en el orden correcto y mostrar resultados solo cuando ambas APIs hubieran devuelto los datos. También aprendí a probar distintas partes de mi aplicación para asegurarme de que funcionara correctamente y a manejar los errores de forma adecuada.

---

## Una Cosa de la que Estoy Orgulloso

Estoy orgulloso de que la aplicación funcione sin problemas desde la entrada hasta la salida. Además, añadí una función que permite a los usuarios consultar el clima de más de una ciudad, manteniendo los resultados organizados de forma clara.

---

## Una Cosa que Mejoraría

Si tuviera más tiempo, mejoraría el diseño utilizando CSS avanzado y añadiría íconos animados para las distintas condiciones climáticas. También me gustaría explorar cómo almacenar las búsquedas recientes usando `localStorage` para mejorar la experiencia del usuario.
