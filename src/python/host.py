import GameInit
import sqlite3
import time
import threading
import twisted_server as TS
from ia import *

DEBUG = True
def host_launch(question_amount, difficulty, theme, port):

    server = TS.Server(port)
    server.start()
    print(server.getLanConnectionCode())

    try:
        # print("fonction lancée")
        my_connexion = sqlite3.connect("log.db")
        my_cursor = my_connexion.cursor()
        game = GameInit.GameInit(difficulty, theme)
        # print("jeu lancé")
        premiere_question = game.ai.generate_text()
        if DEBUG : print("first question :" + game.ai.get_question(1))
        # print("première question crée")
        def create_questions_serie(n):
            if DEBUG : print("create question thread started")
            n = n - 1 #on enleve la première question
            for i in range(0, n):
                time.sleep(1)
                game.ai.next_question()

        thread = threading.Thread(target=create_questions_serie(question_amount))
        thread.start()
        # create_questions_serie(n)
        # print("demarrage du serveur")
        
        game.add_player("DEFAULT", "0.0.0.0") # create the players table if not exist
        
        if DEBUG : print("start server")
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
                    my_cursor.execute("SELECT * FROM players WHERE ip = ?", (ip,))
                    if my_cursor.fetchone() is None: #si l'ip n'est pas dans la base, l'ajouter et l'envoyer dans la cession de jeu
                        if DEBUG : print(f"new player : {msg}, {ip}")
                        game.add_player(msg, ip)
                        q1 = game.ai.get_question(1)

                        #server.broadcastMessage(message="test??")
                        server.boardcastMessageToClient(message=q1, ip=ip)
                    else :
                        my_cursor.execute("SELECT id_question FROM players WHERE ip = ?", (ip,))
                        id_q = my_cursor.fetchone()
                        if DEBUG : print(id_q)

                        if  id_q[0] >= question_amount: # When the player already finished just send the leaderboard
                            if DEBUG : print("send leaderboard to " + ip)
                            global player_ip = ip #TODO: a faire
                            pass # leaderboard
                            server.boardcastMessageToClient(message=game.getLeaderboard(ip), ip=ip)

                        else :

                            # TODO fix -> Erreur: Error binding parameter 1: type 'tuple' is not supported
                            # either in ai answer or player add point
                            # add player seems to not add new correctly 
                            score = 0 #unused for now
                            if (msg!="None"):
                                score = game.ai.answer(msg ,ip, id_q[0]) # send answer

                            #get next question & change player id_question
                            next_q = None
                            print("getting next queston")
                            while next_q == None:
                                time.sleep(1)
                                next_q = game.ai.get_question(id_q[0]+1)

                            if DEBUG : print("next q : " + next_q)                            
                            my_cursor.execute("UPDATE players SET id_question = id_question + 1 WHERE ip = ?", (ip,))

                            server.boardcastMessageToClient(message=next_q, ip=ip)
                            print("send score " + str(score) + " to " + ip)
                            server.boardcastMessageToClient(message=str(score), ip=ip)



                    my_connexion.commit()

    except Exception as e:
        print(f"Erreur in server logic: {e}")
    return "error"



# print(host_launch(10)) 192.168.1.12  :  bombardillo crocodillo