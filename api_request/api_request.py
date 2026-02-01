import requests
api_key = "API_KEY"
API_URL = "http://api.weatherstack.com/current"

def fetch_data(city="Alexandria"):
    params = {
        "access_key": api_key,
        "query": city }
    try:
        response = requests.get(API_URL, params=params)
        response.raise_for_status()
        #print(response.text)
        
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"There is an error: {e}")
        return None

#fetch_data()
