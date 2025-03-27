# NSI Project - Prométhée

## Spécificités du Projet

Prométhée est une application web interactive permettant aux utilisateurs de participer à des battles de culture générale générées par une intelligence artificielle. Les utilisateurs peuvent créer ou rejoindre des parties, répondre à des questions sur différents thèmes et niveaux de difficulté, et consulter un classement.

## Organisation des Fichiers

- **index.html** : Page principale pour rejoindre ou créer une partie.
- **page/** : Contient les pages spécifiques de l'application.
  - `game.html` : Page de jeu où les utilisateurs répondent aux questions.
  - `score.html` : Page affichant le classement des joueurs.
- **style/** : Dossier contenant les fichiers de style.
  - `main_style.css` : Style principal pour la page d'accueil.
  - `game-style.css` : Style pour la page de jeu.
  - `score-style.css` : Style pour la page de classement.
  - `palette.scss` : Palette de couleurs utilisée dans les fichiers SCSS.
- **js/** : Dossier contenant les fichiers JavaScript.
  - `main-js.js` : Gestion des interactions sur la page d'accueil.
  - `game.js` : Gestion des interactions sur la page de jeu.
  - `score.js` : Gestion des interactions sur la page de classement.
- **src/python/** : Contient les fichiers backend pour la logique du jeu.
  - `WebUi-API.py` : API Flask pour gérer les interactions entre le frontend et le backend.
  - `ia.py` : Gestion des interactions avec l'IA pour générer des questions.
  - `GameInit.py` : Initialisation et gestion des parties.
  - `twisted_server.py` et `twisted_client.py` : Gestion des connexions réseau.
  - `player.py` : Gestion des joueurs et des scores.

## Fonctionnalités

- **Créer une partie** : Choisissez un pseudo, un thème, un nombre de questions et une difficulté.
- **Rejoindre une partie** : Entrez un pseudo et un code pour rejoindre une partie existante.
- **Répondre aux questions** : Répondez aux questions générées par l'IA.
- **Classement** : Consultez le classement des joueurs après la partie.

## Instructions

### Exécution sous forme de `.exe`

- Une version exécutable sera disponible pour simplifier l'utilisation. Il suffira de lancer le fichier `.exe` pour démarrer le projet.

### Exécution via les sources

1. **Créer une partie** :
   - Remplissez le formulaire avec votre pseudo, le thème, le nombre de questions et la difficulté.
   - Cliquez sur "Créer".
   - Partagez le code généré avec les autres joueurs.

2. **Rejoindre une partie** :
   - Entrez votre pseudo et le code de la partie.
   - Cliquez sur "Rejoindre".

3. **Jouer** :
   - Répondez aux questions affichées.
   - Consultez votre score et le classement à la fin.

Pour exécuter le projet via les sources, lancez le fichier `WebUi-API.py` :
```bash
python src/python/WebUi-API.py
```

## Dépendances

- **Backend** : Flask, Twisted, SQLite.
- **Frontend** : HTML, CSS, JavaScript.

## Auteurs

- Clément Martini
