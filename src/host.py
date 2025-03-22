import GameInit
import sqlite3
import threading
import twisted_server as TS
from ia import *

difficulty = "1"
theme = "calcul mental"

def host_launch(question_amount):

    global difficulty, theme

    try:
        # print("fonction lancée")
        my_connexion = sqlite3.connect("log.db")
        my_cursor = my_connexion.cursor()
        game = GameInit.GameInit(difficulty, theme) ## where do you give them ?  you might want to make a util function that give a random theme from a defined list
                                              ## (not a class you already made things harder by doing almost anything with them)
        # print("jeu lancé")
        premiere_question = game.ai.generate_text()
        # print("première question crée")
        def create_questions_serie(n):
            n = n - 1
            for i in range(0, n):
                game.ai.next_question()

        thread = threading.Thread(target=create_questions_serie(question_amount))
        thread.start()
        # create_questions_serie(n)
        # print("demarrage du serveur")
        server = TS.Server(22222)
        server.start()
        print(server.getLanConnectionCode())
        verifier = True #lancement du serveur
        while verifier:
            # print("en attente de connexion")
            if server.hasRecievedNewData(): #si le serveur recoit des nouvelles données
                data = server.getRecievedData()
                print(data)
                for data in data:
                    lst = data.split(":") #créer une liste pour vérifier si il a pas de ":" en trop
                    if len(lst) >= 2: #si il y a un ":" en trop dans la liste on le rejoint le reste au message
                        msg = lst[1:]
                        ip = lst[0]
                        msg = "".join(msg)
                    my_cursor.execute("SELECT * FROM players WHERE ip = ?", (ip))
                    if my_cursor.fetchone() is None: #si l'ip n'est pas dans la base, l'ajouter et l'envoyer dans la cession de jeu
                        game.add_player(msg, ip)
                        game.session(ip, premiere_question, server, question_amount) #envoyer le joueur dans la cession

                    ## TODO you have to manage other messages as well 
                    ## (note the answer or send the top 10 player like this : "username1: score_u1,username2, score_u2, ect...")
                    
                    my_connexion.commit()

    except Exception as e:
        print(f"Erreur: {e}")
    return "error"



#print(host_launch(10))