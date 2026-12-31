import sys
from datetime import datetime
import requests
from task2_api_fetch import get_coordinates, get_weather


class Tee:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, data):
        for s in self.streams:
            s.write(data)

    def flush(self):
        for s in self.streams:
            s.flush()

def main():
    log_file = open("sample_output.txt", "a")
    original_stdout = sys.stdout
    sys.stdout = Tee(sys.stdout, log_file)

    try:
        print(f"\n=== Run: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ===")
        print("=" * 40)
        print("Current Weather (Open-Meteo)")
        print("=" * 40)

        while True:
            city = input("\nEnter city name: ").strip()
            if not city:
                print("City name cannot be empty.")
                continue

            try:
                name, country, lat, lon = get_coordinates(city)
                weather = get_weather(lat, lon)

                print(f"\n--- Weather for {name}, {country} ---")
                print(f"Coordinates      : {lat}, {lon}")
                print(f"Temperature      : {weather['temperature']} °C")
                print(f"Wind speed       : {weather['windspeed']} km/h")
                print(f"Wind direction   : {weather['winddirection']}°")
                print(f"Observed at      : {weather['time']}")

            except ValueError as error:
                print(f"Could not fetch weather: {error}")
            except requests.RequestException as error:
                print(f"Network/API error: {error}")

            choice = input(
                "\nPress Enter to search another city, or type 'exit' to quit: "

                    ).strip().lower()
            if choice in ("exit", "quit", "q", "no", "n"):
                print("Goodbye!")
                break

    except KeyboardInterrupt:
        print("\n\nInterrupted. Goodbye!")

    finally:
        sys.stdout = original_stdout
        log_file.close()


if __name__ == "__main__":
    main()
