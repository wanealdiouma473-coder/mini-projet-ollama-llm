
from html import escape
from pathlib import Path

import streamlit as st

from config import DEFAULT_MODEL
from llm import get_available_models, generate_response
from utils.history import (
    initialize_history,
    add_message,
    get_history
)
from utils.conversations import (
    create_conversation,
    get_conversation,
    list_conversations,
    save_message
)

AI_AVATAR_PATH = Path(__file__).parent / "assets" / "assistant_ia.svg"

# Configuration de la page
st.set_page_config(
    page_title="Mon Assistant IA",
    page_icon=str(AI_AVATAR_PATH),
    layout="centered"
)

# Initialisation
initialize_history(st.session_state)
conversations = list_conversations()
conversation_ids = {conversation["id"] for conversation in conversations}
requested_conversation_id = st.query_params.get("conversation_id")
active_conversation_id: str | None = st.session_state.get("active_conversation_id")
if requested_conversation_id in conversation_ids:
    active_conversation_id = requested_conversation_id

if active_conversation_id not in conversation_ids:
    active_conversation_id = None
st.session_state["active_conversation_id"] = active_conversation_id

if active_conversation_id is None:
    st.session_state["messages"] = []
else:
    active_conversation = get_conversation(active_conversation_id)
    st.session_state["messages"] = active_conversation["messages"]

# Titre
st.title("Mon assistant conversationnel")
st.caption("Assistant local propulsé par Ollama.")

# Sélection du modèle
try:
    available_models = get_available_models()

    if available_models:
        default_index = (
            available_models.index(DEFAULT_MODEL)
            if DEFAULT_MODEL in available_models
            else 0
        )

        selected_model = st.sidebar.selectbox(
            "Choisir un modèle",
            available_models,
            index=default_index
        )
    else:
        st.error("Aucun modèle Ollama disponible.")
        st.stop()

except ConnectionError as error:
    st.error(str(error))
    st.stop()

# Liste des conversations
st.sidebar.divider()
st.sidebar.subheader("Conversations")

if st.sidebar.button(
    "Nouvelle conversation",
    key="new_conversation",
    use_container_width=True
):
    st.query_params.clear()
    st.session_state["active_conversation_id"] = None
    st.session_state["messages"] = []
    st.rerun()

for conversation in conversations:
    title = conversation["title"]
    label = title if len(title) <= 32 else f"{title[:29].rstrip()}..."
    is_active = conversation["id"] == active_conversation_id
    st.sidebar.markdown(
        f'<a href="?conversation_id={conversation["id"]}" '
        f'target="_self" '
        f'title="{escape(title, quote=True)}" '
        f'aria-current="{"page" if is_active else "false"}" '
        f'style="display:block; padding:0.35rem 0; color:inherit; '
        f'text-decoration:none; font-weight:{"600" if is_active else "400"};">'
        f'{escape(label)}</a>',
        unsafe_allow_html=True,
    )

# Affichage de l'historique
for message in get_history(st.session_state):
    with st.chat_message(
        message["role"],
        avatar=str(AI_AVATAR_PATH) if message["role"] == "assistant" else None
    ):
        st.markdown(message["content"])

# Zone de saisie
question = st.chat_input("Posez votre question...")

if question:
    if active_conversation_id is None:
        active_conversation_id = create_conversation()
        st.session_state["active_conversation_id"] = active_conversation_id

    add_message(st.session_state, "user", question)
    save_message(active_conversation_id, "user", question)

    with st.chat_message("user"):
        st.markdown(question)

    try:
        with st.chat_message(
            "assistant",
            avatar=str(AI_AVATAR_PATH)
        ), st.spinner("L'assistant réfléchit..."):
            response = generate_response(
                selected_model,
                get_history(st.session_state)
            )

            st.markdown(response)

            add_message(
                st.session_state,
                "assistant",
                response
            )
            save_message(active_conversation_id, "assistant", response)

    except ConnectionError as error:
        st.error(str(error))
    else:
        st.rerun()
