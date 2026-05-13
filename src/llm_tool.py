# src/llm_tool.py
import ollama
import logging
import json

logger = logging.getLogger(__name__)

def ask_llm(prompt):
    try:
        response = ollama.chat(
            model="llama3.2",
            messages=[{"role": "user", "content": prompt}]
        )
        logger.info("Successfully got response from Ollama")
        return response["message"]["content"]

    except Exception as e:
        logger.error(f"Ollama error: {e}")
        return None
    
def ask_llm_json(prompt):
    try:
        response = ollama.chat(
            model="llama3.2",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant. Always respond with valid JSON only. No explanation, no markdown, no extra text — just raw JSON."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        raw = response["message"]["content"]
        
        # Strip markdown code fences if present
        raw = raw.strip()
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        
        parsed = json.loads(raw.strip())
        
        # Unwrap if LLM returned {"cities": [...]} instead of [...]
        if isinstance(parsed, dict):
            for value in parsed.values():
                if isinstance(value, list):
                    parsed = value
                    break

        logger.info("Successfully got JSON response from Ollama")
        return parsed

    except json.JSONDecodeError as e:
        logger.error(f"LLM returned invalid JSON: {e}")
        return None
    except Exception as e:
        logger.error(f"Ollama error: {e}")
        return None