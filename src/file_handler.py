import json
import logging

logger = logging.getLogger(__name__)

def save_to_json(data, filepath):
    try:
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
        logger.info(f"Data saved successfully to {filepath}")
    except Exception as e:
        logger.error(f"Error saving data to {filepath}: {e}")