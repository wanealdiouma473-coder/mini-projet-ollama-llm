# Mini-projet : Assistant conversationnel intelligent avec LLM et Ollama

## 1. Présentation du projet

Ce projet consiste à développer un assistant conversationnel intelligent utilisant un modèle de langage local (LLM) exécuté avec Ollama.

L'application permet de poser des questions et de recevoir des réponses générées par le modèle sélectionné dans Ollama.

## 2. Technologies utilisées

- Python 3.10 ou plus récent
- Ollama
- Un modèle Ollama installé (Llama 3.2 par défaut)
- Streamlit
- Requests
- Git et GitHub

## 3. Fonctionnalités

- Communication avec un modèle LLM local.
- Envoi de questions et réception des réponses.
- Affichage des échanges sous forme de conversation.
- Sauvegarde des conversations dans une base de données SQLite locale.
- Liste des conversations dans la barre latérale et possibilité de les rouvrir.
- Création automatique d'un titre à partir du premier message.
- Sélection du modèle de langage.
- Consigne système définie dans `config.py`.
- Gestion des erreurs de communication avec Ollama.

## 4. Installation et démarrage

### Prérequis

- Python 3.10 ou plus récent installé.
- Ollama installé et démarré sur `http://localhost:11434`.

Si l'application ne parvient pas à joindre Ollama, démarrez le service dans un
terminal séparé et laissez-le ouvert :

```powershell
ollama serve
```

### Installer et tester Ollama depuis le terminal

Dans PowerShell ou le terminal Windows, téléchargez le modèle par défaut :

```powershell
ollama pull llama3.2
```

Testez-le directement dans le terminal :

```powershell
ollama run llama3.2
```

Saisissez quelques questions, par exemple `Présente-toi en français` et
`Explique simplement ce qu'est un LLM`, puis quittez avec `/bye`.
Pour vérifier les modèles installés et les informations du modèle :

```powershell
ollama list
ollama show llama3.2
```

Le projet utilise le modèle local `llama3.2` comme choix par défaut. La commande
`ollama show` affiche les détails propres à la version installée (notamment le
nombre de paramètres et la quantification). La liste des modèles disponibles
dans l'application est récupérée auprès d'Ollama.

### Installation des dépendances

À la racine du dépôt :

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### Lancement de l'application

Laissez Ollama démarré, puis lancez :

```bash
python -m streamlit run app.py
```

L'application sera accessible à l'adresse :

`http://localhost:8501`

Ollama doit rester démarré pendant l'utilisation. Si l'application ne trouve
pas de modèle, vérifiez `ollama list`, puis téléchargez-en un avec
`ollama pull <nom-du-modèle>`.
Les conversations sont enregistrées localement dans `data/conversations.db`
et restent disponibles après le redémarrage de l'application.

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
│   ├── history.py
│   └── conversations.py
├── tests/
│   └── test_conversations.py
├── assets/
│   └── assistant_ia.svg
├── data/
│   └── conversations.db (créé automatiquement, non versionné)
└── screenshots/
    └── interface.png
```

## 6. Modèle utilisé

Le modèle par défaut est Llama 3.2, exécuté localement avec Ollama. D'autres
modèles déjà installés peuvent être sélectionnés dans la barre latérale.

## 7. Capture d'écran

![Capture de l'interface Streamlit](screenshots/interface.png)

## 8. Auteur

Projet individuel réalisé dans le cadre du mini-projet Python sur les LLM et Ollama.