import os
from dotenv import load_dotenv

# Charger le fichier .env
load_dotenv()

# Récupérer la clé API
api_key = os.getenv("API_KEY")

print(f"Ma clé API est : {api_key}")


from openai import OpenAI

client = OpenAI(
  api_key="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"
)

completion = client.chat.completions.create(
  model="gpt-4o-mini",
  store=True,
  messages=[
    {"role": "user", "content": "write a haiku about ai"}
  ]
)

print(completion.choices[0].message)
