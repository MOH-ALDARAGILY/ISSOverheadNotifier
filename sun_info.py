import requests
from datetime import datetime

API_URL = "https://api.sunrise-sunset.org/json"


class SunInfo:
    def __init__(self, location):
        self._sunrise = None
        self._sunset = None
        self._location = location
        self._get_sunrise_sunset()

    @property
    def sunrise(self):
        return self._sunrise

    @property
    def sunset(self):
        return self._sunset

    def _get_sunrise_sunset(self):
        try:
            response = requests.get(
                API_URL,
                {
                    "lat": self._location.latitude,
                    "lng": self._location.longitude,
                    "formatted": 0,
                },
            )
            response.raise_for_status()  # Raise an exception for bad status codes
            data = response.json()
            self._sunrise = datetime.fromisoformat(data["results"]["sunrise"])
            self._sunset = datetime.fromisoformat(data["results"]["sunset"])
        except requests.exceptions.RequestException as error:
            print(f"Error fetching sun information: {error}")

    def is_night(self, time_as_timestamp):
        return not self._sunrise < time_as_timestamp < self._sunset
