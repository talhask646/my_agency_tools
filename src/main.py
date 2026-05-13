import logging
from weather_tool import get_weather
from file_handler import save_to_json
from llm_tool import ask_llm, ask_llm_json

# Setup logging
logging.basicConfig(level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("logs/weather.log"),
        logging.StreamHandler()  # still prints to terminal too
    ])

logger = logging.getLogger(__name__)

# Run
results = []
cities = input("Enter city names separated by commas: ").split(",")

logger.info(f"Starting weather fetch for {len(cities)} cities")

for city in cities:
    weather = get_weather(city.strip())
    if weather:
        results.append(weather)

save_to_json(results, "outputs/weather_output.json")

logger.info(f"Done. {len(results)} cities saved.")


# Build a prompt using real weather data
weather_summary = "\n".join([
    f"{w['city']}: {w['temp_c']}°C, {w['description']}, humidity {w['humidity']}%"
    for w in results
])

prompt = f"""You are a weather reporter. Based on the following weather data, 
write a short, friendly weather report in 3-4 sentences:

{weather_summary}"""

report = ask_llm(prompt)
print("\n--- Weather Report ---")
print(report)

# Ask LLM to analyze weather data as JSON
json_prompt = f"""Analyze this weather data and return a JSON array.
Each object must have these exact keys:
- city
- temp_c
- condition (one of: hot, warm, cold)
- recommendation (one short sentence advice for the day)

Weather data:
{weather_summary}"""

analysis = ask_llm_json(json_prompt)

if analysis:
    print("\n--- Weather Analysis (Structured) ---")
    for item in analysis:
        print(f"{item['city']} → {item['condition'].upper()} | {item['recommendation']}")