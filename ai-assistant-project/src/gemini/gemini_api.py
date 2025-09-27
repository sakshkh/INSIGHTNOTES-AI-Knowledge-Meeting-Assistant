class GeminiAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://gemini.googleapis.com/v1"

    def fetch_data(self, query):
        import requests

        url = f"{self.base_url}/data"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        response = requests.post(url, json={"query": query}, headers=headers)
        return response.json()

    def process_response(self, response):
        # Process the response from the Gemini API
        if 'data' in response:
            return response['data']
        else:
            raise ValueError("Invalid response format")