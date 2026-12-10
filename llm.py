
import requests
from config import OLLAMA_URL, SYSTEM_PROMPT


def get_available_models():
    """Récupère les modèles disponibles dans Ollama."""
    try:
        response = requests.get(
            f"{OLLAMA_URL}/tags",
            timeout=10
        )
        response.raise_for_status()

        models = response.json().get("models", [])
        return [model["name"] for model in models]

    except requests.RequestException as error:
        raise ConnectionError(
            "Impossible de communiquer avec Ollama. "
            "Vérifiez qu'Ollama est démarré."
        ) from error


def generate_response(model, messages):
    """Envoie les messages au modèle et récupère sa réponse."""

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            *messages
        ],
        "stream": False
    }

    try:
        response = requests.post(
            f"{OLLAMA_URL}/chat",
            json=payload,
            timeout=300
        )
        response.raise_for_status()

        return response.json()["message"]["content"]

    except requests.RequestException as error:
        raise ConnectionError(
            "Erreur lors de la communication avec Ollama."
        ) from error
