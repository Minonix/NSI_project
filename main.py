from player import player
from ia import ia
from game_party import party

class main:
    def __init__(self, id, players, questions):
        self.party = None
        self.ai = self.ai.IA("gemini-2.0-flash")
        self.state = "in game"
        
    def IA(self, model):
        self.ai = ia(model)
        return self.ai
        
    def create_party(self, id, players, questions):
        self.party = party(id, players, questions)
        return self.party

    def add_player(self, player):
        self.party.add_player(player)
        return self.players
    
    def cession(self):
        while self.state == "in game":
            if self.party.close_party():
                self.state = "game over"
                return "The game is over"
            