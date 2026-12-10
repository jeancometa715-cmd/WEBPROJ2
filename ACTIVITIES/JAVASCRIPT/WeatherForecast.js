
const readline = require("readline");

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

function ask(question) {
    return new Promise(resolve => {
        rl.question(question, resolve);
    });
}

async function getWeather() {
    try {
        console.log("\n===== WEATHER FORECAST APPLICATION =====");

        const city = await ask("Enter city name: ");

        if (!city.trim()) {
            console.log("Please enter a city name.");
            return;
        }

        // Find the city's coordinates
        const geoResponse = await fetch(
            `https://geocoding-api.open-meteo.com/v1/search?name=${encodeURIComponent(city)}&count=1&language=en&format=json`
        );

        if (!geoResponse.ok) {
            throw new Error("Unable to connect to the location service.");
        }

        const geoData = await geoResponse.json();

        if (!geoData.results || geoData.results.length === 0) {
            console.log("City not found.");
            return;
        }

        const location = geoData.results[0];

        // Get weather information
        const weatherResponse = await fetch(
            `https://api.open-meteo.com/v1/forecast?latitude=${location.latitude}&longitude=${location.longitude}&current=temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,wind_speed_10m`
        );

        if (!weatherResponse.ok) {
            throw new Error("Unable to retrieve weather information.");
        }

        const weatherData = await weatherResponse.json();
        const weather = weatherData.current;

        const conditions = {
            0: "Clear Sky",
            1: "Mainly Clear",
            2: "Partly Cloudy",
            3: "Overcast",
            45: "Fog",
            48: "Depositing Rime Fog",
            51: "Light Drizzle",
            53: "Moderate Drizzle",
            55: "Heavy Drizzle",
            61: "Slight Rain",
            63: "Moderate Rain",
            65: "Heavy Rain",
            71: "Slight Snow",
            73: "Moderate Snow",
            75: "Heavy Snow",
            80: "Rain Showers",
            81: "Moderate Rain Showers",
            82: "Violent Rain Showers",
            95: "Thunderstorm"
        };

        console.log("\n===== WEATHER REPORT =====");
        console.log(`City: ${location.name}`);
        console.log(`Country: ${location.country}`);
        console.log(`Date and Time: ${weather.time}`);
        console.log(`Temperature: ${weather.temperature_2m} °C`);
        console.log(`Feels Like: ${weather.apparent_temperature} °C`);
        console.log(`Condition: ${conditions[weather.weather_code] || "Unknown"}`);
        console.log(`Humidity: ${weather.relative_humidity_2m}%`);
        console.log(`Wind Speed: ${weather.wind_speed_10m} km/h`);
        console.log(`Precipitation: ${weather.precipitation} mm`);

    } catch (error) {
        console.log("Error:", error.message);
    }
}

async function menu() {
    let choice;

    do {
        console.log("\n===== MAIN MENU =====");
        console.log("1. Check Weather");
        console.log("2. Exit");

        choice = await ask("Choose an option: ");

        if (choice === "1") {
            await getWeather();
        } else if (choice === "2") {
            console.log("Thank you for using Weather Forecast!");
        } else {
            console.log("Invalid choice.");
        }

    } while (choice !== "2");

    rl.close();
}

menu();
