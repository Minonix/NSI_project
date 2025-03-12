import sqlite3

class player:
    """
    Represents a player with an ID, name, and score.

    Attributes:
        id (int): The unique identifier for the player.
        name (str): The name of the player.
        score (int): The score of the player, default is 0.
    """
    def __init__(self, id, name, score=0):
        """
        Initializes a new player with the given ID, name, and score.

        Args:
            id (int): The unique identifier for the player.
            name (str): The name of the player.
            score (int, optional): The initial score of the player. Defaults to 0.
        """
        self.id = id
        self.name = name
        self.score = score
        self.my_connexion = sqlite3.connect("log.db")
        self.cursor = self.my_connexion.cursor()

    def add_point(self, point):
        """
        Adds a specified number of points to the player's score.

        Args:
            point (int): The number of points to add to the player's score.

        Returns:
            int: The updated score of the player.
        """
        self.score += point
        request = f"""UPDATE player SET score = {self.score} WHERE id = {self.id};"""
        self.cursor.execute(request)
        self.my_connexion.commit()
        return self.score
        