# README.md for Weather App

# 🌤️ Weather App

## Description
A responsive web application that fetches real-time weather data using the **OpenWeatherMap API**.  
The app includes:

- City search with auto-complete suggestions via **API Ninjas**
- Weather details including temperature, humidity, and wind speed
- Dynamic weather icon display
- Reset and Search buttons
- Fully responsive design using **TailwindCSS**

---

## Features

1. **City Search**: Users can type a city name and get weather data.
2. **Autocomplete Suggestions**: City suggestions appear as the user types.
3. **Weather Details**: Shows temperature, humidity, wind speed, and weather icon.
4. **Reset Functionality**: Clear the search and reset the displayed data.
5. **Responsive UI**: Works on desktop and mobile screens.

---

## How It Works (Algorithmic Flow)

1. User types a city in the search bar.
2. App sends a request to **OpenWeatherMap API** to fetch weather data.
3. The app updates:
   - Temperature
   - City name
   - Humidity
   - Wind speed
   - Weather icon
4. If city is not found, user sees an alert.
5. Autocomplete uses **API Ninjas** to suggest city names dynamically.
6. Reset button clears the fields and restores default values.

---

## Technology Stack

- **HTML5** – Webpage structure and layout
- **CSS3 / TailwindCSS** – Styling and responsive design
- **JavaScript (ES6)** – App logic and DOM manipulation
- **jQuery v3.6+** – AJAX requests for autocomplete
- **OpenWeatherMap API** – Real-time weather data
- **API Ninjas City API** – City name autocomplete suggestions

---

## Setup Instructions

1. Clone or download the project files.
2. Open `index.html` in a modern browser.
3. Replace the API keys in the script:
   ```javascript
   const apiKey = "YOUR_OPENWEATHERMAP_API_KEY";
   const cityApiKey = "YOUR_API_NINJAS_API_KEY";
   ```
4. Type a city name in the search bar and click **Search**.
5. Click **Reset** to clear the fields.

---

## Notes

- The app uses **metric units** (°C for temperature, km/h for wind).
- Ensure you have a valid internet connection to fetch API data.
- Works best in Chrome, Firefox, or Edge.