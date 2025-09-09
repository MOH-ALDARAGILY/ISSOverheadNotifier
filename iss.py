import requests

API_URL = "http://api.open-notify.org/iss-now.json"


class Iss:
    def __init__(self):
        self._latitude = None
        self._longitude = None
        self._get_current_location()

    @property
    def latitude(self):
        return self._latitude

    @property
    def longitude(self):
        return self._longitude

    def _get_current_location(self):
        try:
            response = requests.get(API_URL)
            response.raise_for_status()  # Raise an exception for bad status codes
            data = response.json()
            self._latitude = float(data["iss_position"]["latitude"])
            self._longitude = float(data["iss_position"]["longitude"])
        except requests.exceptions.RequestException as error:
            print(f"Error fetching ISS data: {error}")

    def is_in_range(self, location):
        self._get_current_location()
        return (self._latitude - 5 < location.latitude < self._latitude + 5) and (
            self._longitude - 5 < location.longitude < self._longitude + 5
        )
