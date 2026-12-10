
def initialize_history(session_state):
    """Initialise l'historique des conversations."""
    if "messages" not in session_state:
        session_state["messages"] = []


def add_message(session_state, role, content):
    """Ajoute un message à l'historique."""
    session_state["messages"].append({
        "role": role,
        "content": content
    })


def get_history(session_state):
    """Retourne l'historique des conversations."""
    return session_state["messages"]


def clear_history(session_state):
    """Réinitialise la conversation."""
    session_state["messages"] = []
