
class party:
    """
    Represents a party with an ID, a list of players, and a question.

    Attributes:
        id (int): The unique identifier for the party.
        players (list): A list of players in the party.
        questions (str): The question associated with the party.
    """
    def __init__(self, id, players: list, question):
        """
        Initializes a new instance of the party class.

        Args:
            id (int): The unique identifier for the party.
            players (list): A list of players in the party.
            question (str): The question associated with the party.
        """
        self.id = id
        self.players = players
        self.questions = question

    def add_players(self, player):
        """
        Adds a player to the party.

        Args:
            player: The player to add to the party.

        Returns:
            list: The updated list of players in the party.
        """
        self.players.append(player)
        return self.players
    
    def close_party(self):
        """
        Closes the party.
        Returns:
            str: A message indicating that the party has been closed.
        """
        self.players.clear()
        return "La partie est terminée"