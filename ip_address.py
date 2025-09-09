import requests


URL = "https://api.ipify.org?format=json"


def get_pubic_ip():
    try:
        # Use a reliable public IP address API
        response = requests.get(URL)
        response.raise_for_status()  # Raise an exception for bad status codes
        public_ip = response.json()["ip"]
        return public_ip
    except requests.exceptions.RequestException as error:
        print(f"Error getting public IP: {error}")
        return None
