from player import player
from ia import ia
from game_party import party

class main:
    def __init__(self):
        self.players = []
        self.questions = []
        self.party = None
        self.state = "in game"
        
    def create_party(self, id, players, questions):
        self.party = party(id, players, questions)
        return self.party

    def add_player(self, player):
        self.party.add_player(player)
        return self.players
    
    def cession(self):
        while self.state == "in game":
            