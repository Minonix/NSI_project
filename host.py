from main import *
import sqlite3

my_connexion = sqlite3.connect("log.db")
my_cursor = my_connexion.cursor()
game = main(diff, theme)
premiere_question = game.ai.generate_text()

def host():
    server = Server(22222)
    server.start()
    print(server.getLanConnectionCode())
    verifier = True
    while verifier:
        if server.hasRecievedNewData():
            data = server.getRecievedData()
        else:
            for message in data:
                ip, msg = message.split(":")
                my_cursor.execute("SELECT * FROM players WHERE ip = ?", (ip))
                if my_cursor.fetchone() is None:
                    game.add_player(msg, ip)
                else:
                    # puis envoyer 1ere question : 
                    # >>> server.boardcastMessageToClient(message, ip)
                    # je ne comprends pas cette partie donc je te laisserais faire
                