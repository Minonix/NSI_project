import sqlite3

my_connexion = sqlite3.connect("log.db")
cursor = my_connexion.cursor()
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
        self.my_connexion = sqlite3.connect("log.db")
        self.cursor = self.my_connexion.cursor()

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

    print(point)

    my_connexion = sqlite3.connect("log.db")
    cursor = my_connexion.cursor()

    score = 0
    if type(point) == str:
        point = point.replace("\n", "")
    point = int(point)
    request = "SELECT score FROM players WHERE ip = ?"
    cursor.execute(request, (ip,))

    result = cursor.fetchone()
    if result is None:
        print(f"No player found with IP: {ip}") # Debugging message
        result = [0]
    print(result)
    score = result[0]

    score += point
    request = "UPDATE players SET score = ? WHERE ip = ?"
    cursor.execute(request, (score, ip))
    my_connexion.commit()
    return score
        