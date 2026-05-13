# src/api.py
from fastapi import FastAPI
from pydantic import BaseModel
from src.weather_tool import get_weather
from src.llm_tool import ask_llm, ask_llm_json 
import logging

logger = logging.getLogger(__name__)

app = FastAPI()

# Define what the incoming request looks like
class WeatherRequest(BaseModel):
    cities: list[str]

@app.get("/")
def root():
    return {"status": "Agency API is running"}

@app.post("/weather")
def weather_endpoint(request: WeatherRequest):
    results = []

    for city in request.cities:
        weather = get_weather(city.strip())
        if weather:
            results.append(weather)

    # Generate AI report
    weather_summary = "\n".join([
        f"{w['city']}: {w['temp_c']}°C, {w['description']}, humidity {w['humidity']}%"
        for w in results
    ])

    prompt = f"""You are a weather reporter. Based on the following weather data,
write a short, friendly weather report in 3-4 sentences:

{weather_summary}"""

    report = ask_llm(prompt)

    return {
        "weather_data": results,
        "report": report
    }