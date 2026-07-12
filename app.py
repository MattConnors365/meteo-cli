import requests
from shared import WMO_CODES

lat = 44.42
lon = 26.08

def get_url(latitude: float, longitude: float) -> str:
    return f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,weather_code"

def form(response: requests.Response) -> None:
    res = response.json()
    data = res["current"]
    
    # Get the text meaning, or default to "Unknown" if code isn't in the dict
    code_description = WMO_CODES.get(data["weather_code"], "Unknown condition")
    
    print("\n==========================================")
    print(f" WEATHER REPORT | Latitude: {res['latitude']} | Longitude: {res['longitude']}")
    print("==========================================")
    print(f" • Temperature: {data['temperature_2m']}°C")
    print(f" • Description: {code_description}")
    print(f" • WMO Code: {data['weather_code']}")
    print("==========================================\n")

def main() -> None:
    form(requests.get(get_url(lat, lon)))

if __name__ == "__main__":
    main()
