from player import player
from ia import *
from player import player
from game_party import party
import sqlite3


class main:
    def __init__(self, difficulty, thema):
        self.ai = self.IA("gemini-2.0-flash", difficulty, thema)
        self.state = "in game"
        self.my_connexion = sqlite3.connect("log.db")
        self.cursor = self.my_connexion.cursor()
        
    def IA(self, model, difficulty, thema):
        self.ai = ia(model, difficulty, thema)
        return self.ai
    
    def add_player(self, name, score, ip):
        request = "CREATE TABLE IF NOT EXISTS players (ip PRIMARY KEY, name TEXT, score INTEGER)"
        self.cursor.execute(request)
        request = "INSERT INTO players (ip, name, score) VALUES (?, ?, ?)"
        self.cursor.execute(request, (ip, name, score))
        self.my_connexion.commit()
    
    def close_party(self):
        self.state = True
        return self.state
    
    def cession(self):
        while self.state == "in game":
            if self.state != "in game":
                self.state = "game over"      
                return "The game is over"

test = main(diff, theme)
# print(test.cession())
# test.add_player("test", 0, "127.0.0.1")
p1 = player("127.0.0.1" , "test", 0)
print(p1.add_point(11))
