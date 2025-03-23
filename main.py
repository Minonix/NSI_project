import webbrowser
import os
import subprocess

# Chemin vers le fichier HTML
file_path = os.path.abspath("index.html")

# Ouvrir le fichier HTML dans le navigateur par défaut
webbrowser.open(f"file://{file_path}")

# Chemin vers le fichier WebUi-API.py
webui_api_path = os.path.abspath("src/python/WebUi-API.py")

# Exécuter WebUi-API.py dans un nouveau processus
subprocess.Popen(["python", webui_api_path])
