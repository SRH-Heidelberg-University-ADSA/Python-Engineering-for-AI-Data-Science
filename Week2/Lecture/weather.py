import requests


def get_temperature(city, latitude, longitude):
    """returns the temperature for a city given the lat and long

    Parameters
    ----------
    city : string
        temperature for a city
    latitude: float
        latitude for the city
    longitude: float
        longitude for the city

    """
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m",
        "forcast_days": 1,
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    return {
        "city": city,
        "temparature": data["current"]["temperature_2m"],
        "time": data["current"]["time"],
    }


# print(get_temperature("heidelberg", 49.4, 8.67))
