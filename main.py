from ia import *
from player import *
import sqlite3


class main:
    def __init__(self, difficulty, thema):
        """
        Initializes the main class with the given difficulty and theme.

        Parameters:
        difficulty (str): The difficulty level of the game.
        thema (str): The theme of the game.

        Attributes:
        ai (object): The AI object initialized with the given model, difficulty, and theme.
        state (str): The current state of the game, initialized to "in game".
        my_connexion (sqlite3.Connection): The connection to the SQLite database.
        cursor (sqlite3.Cursor): The cursor object to execute SQL commands.
        """
        # Initialize the AI with the given model, difficulty, and theme
        self.ai = self.IA("gemini-2.0-flash", difficulty, thema)

        # Set the initial state of the game to "in game"
        self.state = "in game"

        # Establish a connection to the SQLite database
        self.my_connexion = sqlite3.connect("log.db")

        # Create a cursor object to execute SQL commands
        self.cursor = self.my_connexion.cursor()
        
    def IA(self, model, difficulty, thema):
        """
        Initializes the AI with the given model, difficulty, and theme.

        Parameters:
        model (str): The model to be used by the AI.
        difficulty (str): The difficulty level of the game.
        thema (str): The theme of the game.
        Returns:
        object: The initialized AI object.
        """
        # Initialize the AI with the given model, difficulty, and theme
        self.ai = ia(model, difficulty, thema)
        return self.ai
    
    def add_player(self, name, ip):
        """
        Adds a new player to the database.

        Parameters:
        name (str): The name of the player.
        score (int): The initial score of the player.
        ip (str): The IP address of the player.

        Returns:
        None
        """
        score = 0
        # Create the players table if it does not exist
        request = "CREATE TABLE IF NOT EXISTS players (ip PRIMARY KEY, name TEXT, score INTEGER)"
        self.cursor.execute(request)

        # Insert the new player's information into the players table
        request = "INSERT INTO players (ip, name, score) VALUES (?, ?, ?)"
        self.cursor.execute(request, (ip, name, score))

        # Commit the transaction to save the changes to the database
        self.my_connexion.commit()
    
    def close_party(self):
        """
        Closes the game party and updates the game state.

        This method sets the game state to True, indicating that the game party is closed.
        It then returns the updated game state.

        Returns:
        bool: The updated game state, which is True indicating the game party is closed.
        """
        # Set the game state to True to indicate the game party is closed
        self.state = True

        # Return the updated game state
        return self.state
    
    def cession(self):
        """
        Continuously checks the game state and updates it when the game is over.

        This method runs in a loop as long as the game state is "in game". If the game state changes,
        it updates the state to "game over" and returns a message indicating that the game is over.

        Returns:
        str: A message indicating that the game is over.
        """
        while self.state == "in game":
            # Check if the game state has changed
            if self.state != "in game":
                # Update the game state to "game over"
                self.state = "game over"
                # Return a message indicating that the game is over
                return "The game is over"

# test = main(diff, theme)
# print(test.cession())
# test.add_player("test", "127.0.0.1")
# p1 = player("127.0.0.1" , "test", 0)
# p2 = player("127.0.0.2" , "test", 0)
# print(add_point(11,"127.0.0.1"))
# print(add_point(10))
