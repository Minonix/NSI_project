import os
from dotenv import load_dotenv

# Charger le fichier .env
load_dotenv()

# Récupérer la clé API
api_key = os.getenv("API_KEY")

print(f"Ma clé API est : {api_key}")

from google import genai

client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model="gemini-2.0-flash", contents="peux tu me dire en français si c'est bien ici l'endroit où on doit te parler ?"
)
print(response.text)