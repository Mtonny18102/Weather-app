import requests

API_KEY = "eadbd24e7e66e0d578d27d63e8570e79"  # <-- Replace with your real API key

city = input("Enter city name (e.g., London or London,GB): ").strip()

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url, timeout=10)
    data = response.json()

    # Check if the request was successful
    if response.status_code == 200 and data.get("cod") == 200:
        temperature = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]

        print(f"\nWeather in {city}")
        print(f"Temperature: {temperature}°C")
        print(f"Condition: {weather}")
        print(f"Humidity: {humidity}%")

    else:
        # Give helpful messages based on API response
        if data.get("cod") == "404":
            print(f"City '{city}' not found. Try checking the spelling or add a country code (e.g., London,GB).")
        elif data.get("cod") == 401:
            print("Invalid API key. Check your API_KEY in the code.")
        else:
            print(f"Error from API: {data.get('message', 'Unknown error')}")

except requests.exceptions.Timeout:
    print("Request timed out. Check your internet connection.")
except requests.exceptions.RequestException as e:
    print(f"Network error: {e}")