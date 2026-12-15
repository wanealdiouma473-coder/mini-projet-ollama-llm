from typing import Any

import requests

from config import OLLAMA_URL, SYSTEM_PROMPT


def get_available_models() -> list[str]:
    """Récupère les modèles disponibles dans Ollama."""
    try:
        response = requests.get(
            f"{OLLAMA_URL}/tags",
            timeout=10
        )
        response.raise_for_status()
    except requests.RequestException as error:
        raise ConnectionError(
            "Impossible de joindre l'API Ollama. Vérifiez que le service est "
            "démarré avec « ollama serve »."
        ) from error

    try:
        data: Any = response.json()
    except requests.exceptions.JSONDecodeError as error:
        raise ConnectionError(
            "Ollama a renvoyé une réponse JSON invalide pour la liste des modèles."
        ) from error

    if not isinstance(data, dict) or not isinstance(data.get("models"), list):
        raise ConnectionError(
            "La réponse d'Ollama ne contient pas une liste de modèles valide."
        )

    models = []
    for item in data["models"]:
        if not isinstance(item, dict) or not isinstance(item.get("name"), str):
            raise ConnectionError(
                "La réponse d'Ollama contient un modèle avec un nom invalide."
            )
        models.append(item["name"])
    return models


def generate_response(model: str, messages: list[dict[str, str]]) -> str:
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
    except requests.RequestException as error:
        raise ConnectionError(
            f"Erreur lors de la communication avec Ollama (modèle : {model}). "
            "Vérifiez qu'Ollama est démarré et que le modèle est installé."
        ) from error

    try:
        data: Any = response.json()
    except requests.exceptions.JSONDecodeError as error:
        raise ConnectionError(
            "Ollama a renvoyé une réponse JSON invalide."
        ) from error

    if (
        not isinstance(data, dict)
        or not isinstance(data.get("message"), dict)
        or not isinstance(data["message"].get("content"), str)
    ):
        raise ConnectionError(
            "La réponse d'Ollama ne contient pas de texte exploitable."
        )

    return data["message"]["content"]
