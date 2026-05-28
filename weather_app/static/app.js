const cityInput = document.getElementById("cityInput");
const searchBtn = document.getElementById("searchBtn");
const errorMsg = document.getElementById("errorMsg");
const resultsContainer = document.getElementById("resultsContainer");

const WEATHER_ICONS = {
  "Cielo despejado": "☀️",
  "Principalmente despejado": "🌤",
  "Parcialmente nublado": "⛅",
  "Nublado": "☁️",
  "Niebla": "🌫",
  "Niebla con escarcha": "🌫",
  "Llovizna ligera": "🌦",
  "Llovizna moderada": "🌦",
  "Llovizna densa": "🌧",
  "Lluvia ligera": "🌧",
  "Lluvia moderada": "🌧",
  "Lluvia intensa": "🌧",
  "Nieve ligera": "🌨",
  "Nieve moderada": "❄️",
  "Nieve intensa": "❄️",
  "Chubascos ligeros": "🌦",
  "Chubascos moderados": "🌧",
  "Chubascos violentos": "⛈",
  "Tormenta": "⛈",
  "Tormenta con granizo ligero": "⛈",
  "Tormenta con granizo intenso": "⛈",
};

function getIcon(description) {
  return WEATHER_ICONS[description] || "🌡";
}

function showError(msg) {
  errorMsg.textContent = msg;
  errorMsg.classList.remove("hidden");
}

function hideError() {
  errorMsg.classList.add("hidden");
}

function addLoadingCard(city) {
  const card = document.createElement("div");
  card.className = "loading-card";
  card.id = `loading-${city}`;
  card.innerHTML = `<span class="loader"></span> Buscando clima para <strong style="margin-left:6px">${city}</strong>...`;
  resultsContainer.prepend(card);
  return card;
}

function removeLoadingCard(city) {
  const card = document.getElementById(`loading-${city}`);
  if (card) card.remove();
}

function buildWeatherCard(data) {
  const card = document.createElement("div");
  card.className = "weather-card";

  const icon = getIcon(data.descripcion);

  card.innerHTML = `
    <button class="remove-btn" title="Eliminar">✕</button>
    <div class="weather-icon">${icon}</div>
    <div class="weather-info">
      <div class="weather-city">${data.ciudad}</div>
      <div class="weather-desc">${data.descripcion}</div>
      <div class="weather-stats">
        <div class="stat">
          <span class="stat-label">Temperatura</span>
          <span class="stat-value">${data.temperatura_celsius}</span>
          <span class="stat-unit">°C</span>
        </div>
        <div class="stat">
          <span class="stat-label">Viento</span>
          <span class="stat-value">${data.velocidad_viento}</span>
          <span class="stat-unit">km/h</span>
        </div>
      </div>
    </div>
  `;

  card.querySelector(".remove-btn").addEventListener("click", () => {
    card.style.transition = "opacity 0.25s";
    card.style.opacity = "0";
    setTimeout(() => card.remove(), 250);
  });

  return card;
}

async function fetchWeather() {
  const city = cityInput.value.trim();
  if (!city) {
    showError("Por favor ingresa el nombre de una ciudad.");
    return;
  }

  hideError();
  searchBtn.disabled = true;
  const loadingCard = addLoadingCard(city);

  try {
    const res = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
    const data = await res.json();

    removeLoadingCard(city);

    if (!res.ok) {
      showError(data.error || "No se pudo obtener el clima.");
      return;
    }

    const card = buildWeatherCard(data);
    resultsContainer.prepend(card);
    cityInput.value = "";
    cityInput.focus();
  } catch {
    removeLoadingCard(city);
    showError("Error de conexión. Verifica tu red e intenta de nuevo.");
  } finally {
    searchBtn.disabled = false;
  }
}

searchBtn.addEventListener("click", fetchWeather);

cityInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter") fetchWeather();
});
