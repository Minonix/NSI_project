# NSI_project - Prométhée

Prométhée est une application web interactive permettant de participer à des battles de culture générale générées par une intelligence artificielle. Les utilisateurs peuvent créer ou rejoindre des parties, répondre à des questions sur différents thèmes et niveaux de difficulté, et consulter un classement.

## Fonctionnalités

- **Créer une partie** : Les utilisateurs peuvent choisir un pseudo, un thème, un nombre de questions et une difficulté pour créer une partie.
- **Rejoindre une partie** : Les utilisateurs peuvent rejoindre une partie existante en entrant un pseudo et un code.
- **Répondre aux questions** : Les questions sont générées dynamiquement par une IA en fonction du thème et de la difficulté choisis.
- **Classement** : Un tableau de classement affiche les scores des joueurs après la partie.

## Technologies Utilisées

- **Frontend** : HTML, CSS (SCSS), JavaScript.
- **Backend** : Python (Flask, Twisted, google-genai), SQLite.
- **IA** : Génération de contenu basée sur des modèles d'IA.

## Installation

### Exécution sous forme de `.exe`

- Une version exécutable sera fournie ulterieurment. Il suffira de lancer le fichier `.exe` pour démarrer le projet.

### Exécution via les sources

1. Clonez le dépôt :
   ```bash
   git clone https://github.com/votre-utilisateur/NSI_project.git
   cd NSI_project
   ```

2. Installez les dépendances Python :
   ```bash
   pip install -r requirements.txt
   ```

3. Lancez le serveur Flask :
   ```bash
   python src/python/WebUi-API.py
   ```

4. Ouvrez `index.html` dans votre navigateur pour commencer.

## Auteurs

- **Clément Martini**
- **Nathan Kadoum**
- **Bastien Faugier**
- **Ewan Varin**

## Licence

Ce projet est sous licence GNU GPL v3. Consultez le fichier `LICENSE` pour plus d'informations.
