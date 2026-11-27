import requests


def response(city: str) -> dict[str: any]:
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1
    }
    response = requests.get(url, params)

    return response.json()["results"][0]

print(response("Tehran"))
