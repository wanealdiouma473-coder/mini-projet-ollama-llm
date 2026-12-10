
import streamlit as st

from config import DEFAULT_MODEL
from llm import get_available_models, generate_response
from utils.history import (
    initialize_history,
    add_message,
    get_history,
    clear_history
)

# Configuration de la page
st.set_page_config(
    page_title="Mon Assistant IA",
    page_icon="🤖",
    layout="centered"
)

# Initialisation
initialize_history(st.session_state)

# Titre
st.title("🤖 Mon Assistant Conversationnel")
st.caption("Propulse par Ollama et Llama 3.2")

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

# Nouvelle conversation
if st.sidebar.button("Nouvelle conversation"):
    clear_history(st.session_state)
    st.rerun()

# Affichage de l'historique
for message in get_history(st.session_state):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Zone de saisie
question = st.chat_input("Posez votre question...")

if question:
    add_message(st.session_state, "user", question)

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("L'assistant réfléchit..."):
            try:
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

            except ConnectionError as error:
                st.error(str(error))
