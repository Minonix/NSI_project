import sqlite3

class player:
    """
    Represents a player with an ID, name, and score.

    Attributes:
        id (int): The unique identifier for the player.
        name (str): The name of the player.
        score (int): The score of the player, default is 0.
    """
    def __init__(self, id, name):
        """
        Initializes a new player with the given ID, name, and score.

        Args:
            id (int): The unique identifier for the player.
            name (str): The name of the player.
            score (int, optional): The initial score of the player. Defaults to 0.
        """
        self.ip = id
        self.name = name
        self.score = 0
        # self.my_connexion = sqlite3.connect("log.db")
        # self.cursor = self.my_connexion.cursor()

def add_point(point, ip):
    """
    Adds a specified number of points to a player's score.

    Args:
        point (str): The number of points to add, as a string. It will be converted to an integer.
        ip (str): The unique identifier for the player.

    Returns:
        int: The updated score of the player.

    Raises:
        ValueError: If the point value cannot be converted to an integer.
    """
    my_connexion = sqlite3.connect("log.db")
    cursor = my_connexion.cursor()
    score = 0
    point = point.replace("\n", "")
    point = int(point)
    request = f"""SELECT score FROM players WHERE ip = "{ip}";"""
    cursor.execute(request)
    score = cursor.fetchone()[0]
    score += point
    request = f"""UPDATE players SET score = {score} WHERE ip = "{ip}";"""
    cursor.execute(request)
    my_connexion.commit()
    # my_connexion.close()
    return score
        