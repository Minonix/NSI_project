import GameInit
import sqlite3
import threading
import twisted_server as TS
from ia import *

def host_launch(question_amount, difficulty, theme, port):

    try:
        # print("fonction lancée")
        my_connexion = sqlite3.connect("log.db")
        my_cursor = my_connexion.cursor()
        game = GameInit.GameInit(difficulty, theme)
        # print("jeu lancé")
        premiere_question = game.ai.generate_text()
        # print("première question crée")
        def create_questions_serie(n):

            MAX = 20
            MIN = 1
            n = n - 1

            if n<MIN: n = MIN
            if n>MAX: n = MAX

            for i in range(0, n):
                game.ai.next_question()

        thread = threading.Thread(target=create_questions_serie(question_amount))
        thread.start()
        # create_questions_serie(n)
        # print("demarrage du serveur")
        server = TS.Server(port)
        server.start()
        print(server.getLanConnectionCode())
        verifier = True #lancement du serveur
        while verifier:
            # print("en attente de connexion")
            if server.hasRecievedNewData(): #si le serveur recoit des nouvelles données
                datalist = server.getRecievedData()
                print(datalist)
                for data in datalist:
                    lst = data.split(":") #créer une liste pour vérifier si il a pas de ":" en trop
                    if len(lst) >= 2: #si il y a un ":" en trop dans la liste on le rejoint le reste au message
                        msg = lst[1:]
                        ip = lst[0]
                        msg = "".join(msg)
                    my_cursor.execute("SELECT * FROM players WHERE ip = ?", (ip))
                    if my_cursor.fetchone() is None: #si l'ip n'est pas dans la base, l'ajouter et l'envoyer dans la cession de jeu
                        game.add_player(msg, ip)
                        server.boardcastMessageToClient(message=game.ai.get_question(0), ip=ip)
                    else :
                        my_cursor.execute("SELECT id_question FORM players WHERE ip = ?", (ip))
                        id_q = my_cursor.fetchone()
                        if  id_q >= question_amount: # When the player already finished just send the leaderboard
                            pass # leaderboard
                            server.boardcastMessageToClient(message=game.getLeaderboard(ip), ip=ip)

                        else :
                            if (msg!="None"):
                                game.ai.answer(msg ,ip, id_q) # send answer

                            #get next question & change player id_question
                            next_q = game.ai.get_question(id_q+1)
                            my_cursor.execute("UPDATE players SET id_question = id_question + 1 WHERE ip = ?", (ip))

                            server.boardcastMessageToClient(message=next_q, ip=ip)


                    
                    my_connexion.commit()

    except Exception as e:
        print(f"Erreur: {e}")
    return "error"



#print(host_launch(10))
