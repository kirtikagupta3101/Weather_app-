import requests

# OpenWeatherMap API key
API_KEY = "YOUR_API_KEY"

# Base URL
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(location):
    """Fetch weather data for the given city or ZIP code."""

    params = {
        "q": location,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        # Make API request
        response = requests.get(BASE_URL, params=params, timeout=10)

        # Handle different API errors
        if response.status_code == 404:
            print("\nError: City or location not found.")
            return

        elif response.status_code == 401:
            print("\nError: Invalid API key.")
            return

        elif response.status_code != 200:
            print("\nError: Unable to fetch weather data.")
            return

        # Convert response into JSON
        data = response.json()

        # Extract weather information
        city = data["name"]
        country = data["sys"]["country"]

        temperature_c = data["main"]["temp"]
        temperature_f = (temperature_c * 9 / 5) + 32

        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"].title()
        wind_speed = data["wind"]["speed"]

        # Display weather information
        print("\n" + "=" * 40)
        print("        CURRENT WEATHER")
        print("=" * 40)

        print(f"Location       : {city}, {country}")
        print(f"Temperature    : {temperature_c:.1f} °C")
        print(f"Temperature    : {temperature_f:.1f} °F")
        print(f"Humidity       : {humidity}%")
        print(f"Condition      : {condition}")
        print(f"Wind Speed     : {wind_speed} m/s")

        print("=" * 40)

    except requests.exceptions.Timeout:
        print("\nError: Request timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        print("\nError: Network connection problem.")

    except requests.exceptions.RequestException:
        print("\nError: Something went wrong while connecting to the weather API.")

    except ValueError:
        print("\nError: Invalid response received from the API.")


# Main program
print("=" * 40)
print("       WEATHER APPLICATION")
print("=" * 40)

while True:
    location = input("\nEnter city name or ZIP code: ").strip()

    # Input validation
    if location == "":
        print("Error: Location cannot be empty.")
        continue

    # Fetch weather
    get_weather(location)

    # Ask whether user wants another search
    choice = input("\nDo you want to search another location? (yes/no): ").strip().lower()

    if choice != "yes":
        print("\nThank you for using the Weather Application!")
        break
