import requests
from config.config import API_BASE_URL, API_KEY

def fetch_company_data(company_id):
    params = {
        "id": company_id,
        "api_key": API_KEY
    }
    response = requests.get(API_BASE_URL, params=params, timeout=20)
    response.raise_for_status()
    return response.json()
