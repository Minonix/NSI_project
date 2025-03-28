from ia import *
from twisted_client import *
from twisted_server import *
import sqlite3


class GameInit:
    def __init__(self, difficulty, thema):
        """
        Args:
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

        Returns:s
        None
        """
        score = 0
        # Create the players table if it does not exist
        request = "CREATE TABLE IF NOT EXISTS players (ip PRIMARY KEY, name TEXT, score INTEGER, id_question INTEGER)"
        self.cursor.execute(request)

        # Insert the new player's information into the players table
        request = "INSERT OR IGNORE INTO players (ip, name, score, id_question) VALUES (?, ?, ?, ?)"
        self.cursor.execute(request, (ip, name, score, 1))

        # Commit the transaction to save the changes to the database
        self.my_connexion.commit()

def getLeaderboard(ip):
        """
        return a str of the top 8 players
        exemple : "1/username1:score,username2:score,ect..."
        """
        rvalue = ""
        connection = sqlite3.connect("log.db")
        cursor = connection.cursor()
        cursor.execute("SELECT ip, name, score FROM players ORDER BY score DESC")
        players = cursor.fetchall()  # Fetch all results
        for i in range(0, len(players)):
            if (i!=0): rvalue+=","
            player = players[i]

            if player[1] != "DEFAULT":
                if i<=8:
                    rvalue += f"{i}/{player[1].strip('\n')}:{player[2]}"
                elif player[0] == ip:
                    # This line of code is concatenating a formatted string to the `rvalue` variable.
                    # Here's a breakdown of the string formatting:
                    rvalue += f"{i}µ{player[1]} : {player[2]}"

        print(rvalue)
        return rvalue

