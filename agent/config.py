import os

from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")


def get_client():
    from google import genai

    if not GOOGLE_API_KEY:
        raise RuntimeError(
            "GOOGLE_API_KEY manquante. Copie .env.example vers .env et renseigne ta clé."
        )
    return genai.Client(api_key=GOOGLE_API_KEY)


def generer(prompt: str, system_instruction: str | None = None) -> str:
    """Appelle Gemini et retourne le texte de la réponse."""
    from google.genai import types

    client = get_client()
    config = None
    if system_instruction:
        config = types.GenerateContentConfig(
            system_instruction=system_instruction
        )
    response = client.models.generate_content(
        model=GEMINI_MODEL, contents=prompt, config=config
    )
    return response.text.strip()
