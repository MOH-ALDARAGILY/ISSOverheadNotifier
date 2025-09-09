import requests


class Location:
    def __init__(self, ip_address):
        self._ip_address = ip_address
        self._longitude = None
        self._latitude = None
        self.get_location()

    @property
    def latitude(self):
        return self._latitude

    @property
    def longitude(self):
        return self._longitude

    def get_location(self):
        api_url = f"https://ipapi.co/{self._ip_address}/json/"
        try:
            response = requests.get(api_url)
            response.raise_for_status()  # Raise an exception for bad status codes
            data = response.json()
            self._latitude = float(data["latitude"])
            self._longitude = float(data["longitude"])
        except requests.exceptions.RequestException as error:
            print(f"Error fetching location: {error}")
