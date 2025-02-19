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

    def add_point(self, point):
        """
        Adds a specified number of points to the player's score.

        Args:
            point (int): The number of points to add to the player's score.

        Returns:
            int: The updated score of the player.
        """
        self.score += point
        return self.score
    
    def answer(self):
        answer = input("votre réponse : ")
        return answer
        