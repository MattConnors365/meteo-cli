import requests

lat = 44.42
lon = 26.08

def get_url(latitude: float, longitude: float) -> str:
    return f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,weather_code"

def form(response: requests.Response) -> None:
    res = response.json()
    data = res["current"]
    print(f"WEATHER DATA. GIVEN COORDINATES: lat # {res["latitude"]}; lon # {res["longitude"]}")
    print(f"Current temperature:")
    print(f"\t- {data["temperature_2m"]} C")
    print(f"Current WMO weather code:")
    print(f"\t- {data["weather_code"]}")
def main() -> None:
    form(requests.get(get_url(lat, lon)))

if __name__ == "__main__":
    main()