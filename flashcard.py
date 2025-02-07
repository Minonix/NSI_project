import random

# Dictionnaire des flashcards
flashcards = {
    "to bloom": "fleurir",
    "stunning": "époustouflant",
    "coastal": "littoral",
    "although": "bien que",
    "to carve": "sculpter",
    "crowd": "la foule",
    "goat": "chèvre",
}



def flashcard_game(flashcards):
    print("Bienvenue dans le jeu de Flashcards !")
    print("Vous pouvez quitter à tout moment en tapant 'exit'.\n")

    while True:
        # Sélectionner une clé aléatoire
        key = random.choice(list(flashcards.keys()))
        # Décider aléatoirement d'afficher la clé ou la valeur
        if random.choice([True, False]):
            # Affiche la clé, demander la valeur
            print(f"Clé : {key}")
            answer = input("Quelle est la valeur correspondante ? ")
            if answer.lower() == "exit":
                print("Merci d'avoir joué !")
                break
            elif answer.strip().lower() == flashcards[key].lower():
                print("Correct !\n")
            else:
                print(f"Faux. La bonne réponse était : {flashcards[key]}\n")
        else:
            # Affiche la valeur, demander la clé
            print(f"Valeur : {flashcards[key]}")
            answer = input("Quelle est la clé correspondante ? ")
            if answer.lower() == "exit":
                print("Merci d'avoir joué !")
                break
            elif answer.strip().lower() == key.lower():
                print("Correct !\n")
            else:
                print(f"Faux. La bonne réponse était : {key}\n")

# Lancer le jeu
flashcard_game(flashcards)