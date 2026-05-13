# src/weather_tool.py
import requests
from datetime import datetime
import logging


logger = logging.getLogger(__name__)

def get_weather(city):
    url = f"https://wttr.in/{city}?format=j1"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        data = response.json()
        
        result = {
            "city": city,
            "temp_c": data["current_condition"][0]["temp_C"],
            "feels_like_c": data["current_condition"][0]["FeelsLikeC"],
            "description": data["current_condition"][0]["weatherDesc"][0]["value"],
            "humidity": data["current_condition"][0]["humidity"],
            "timestamp": datetime.now().isoformat()
        }

        logger.info(f"Successfully fetched weather for {city}")
        return result

    except requests.exceptions.HTTPError as e:
        logger.error(f"HTTP Error for {city}: {e}")
    except requests.exceptions.ConnectionError:
        logger.error(f"Connection failed for {city} - no internet")
    except KeyError as e:
        logger.error(f"Unexpected API response for {city}: {e}")

