# Mini-projet : Assistant conversationnel intelligent avec LLM et Ollama

## 1. Présentation du projet

Ce projet consiste à développer un assistant conversationnel intelligent utilisant un modèle de langage local (LLM) exécuté avec Ollama.

L'application permet aux utilisateurs de poser des questions et de recevoir des réponses générées par le modèle Llama 3.2.

## 2. Technologies utilisées

- Python 3.13
- Ollama
- Llama 3.2
- Streamlit
- Requests
- Git et GitHub

## 3. Fonctionnalités

- Communication avec un modèle LLM local.
- Envoi de questions et réception des réponses.
- Affichage des échanges sous forme de conversation.
- Conservation de l'historique pendant la session.
- Réinitialisation d'une conversation.
- Sélection du modèle de langage.
- Gestion des erreurs de communication avec Ollama.

## 4. Installation

### Prérequis

- Python installé.
- Ollama installé.
- Un modèle téléchargé avec Ollama.

### Installation des dépendances

```bash
pip install -r requirements.txt
```

### Lancement de l'application

Démarrer Ollama, puis exécuter :

```bash
streamlit run app.py
```

L'application sera accessible à l'adresse :

`http://localhost:8501`

## 5. Structure du projet

```text
mini-projet-llm-ollama/
├── app.py
├── llm.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
├── utils/
│   ├── __init__.py
│   └── history.py
└── screenshots/
```

## 6. Modèle utilisé

Le modèle utilisé est Llama 3.2, exécuté localement avec Ollama.

## 7. Auteur

Projet individuel réalisé dans le cadre du mini-projet Python sur les LLM et Ollama.