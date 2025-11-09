import requests


class ServiceHTTPClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def getCall(self, endpoint: str):
        response = requests.get(f"{self.base_url}/{endpoint}")
        return response.json()
