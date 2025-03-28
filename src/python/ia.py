import os
from google import genai
from dotenv import load_dotenv
import sqlite3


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

    print("pts :", point)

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

    print(f"updating score from {score} to {score+point} for : {ip}")

    score += point
    request = "UPDATE players SET score = ? WHERE ip = ?"
    cursor.execute(request, (score, ip))
    my_connexion.commit()

    print("score updated")

    return score


class ia:
    """
    A class to interact with the Google AI model.

    Attributes
    ----------
    model : str
        The name of the AI model to use.
    client : genai.Client
        The client instance to interact with the AI model.

    Methods
    -------
    _initialize_client():
        Initializes the client with the API key from the .env file.
    get_client():
        Returns the client instance.
    """

    def __init__(self, model, theme, difficulty):
        self.model = model
        self.client = self._initialize_client()
        self.my_connexion = sqlite3.connect("log.db")
        self.cursor = self.my_connexion.cursor()
        self.create_history_table_db()
        self.theme = theme
        self.difficulty = difficulty

    def _initialize_client(self):
        """
        Initializes the client with the API key from the .env file.

        Returns
        -------
        genai.Client
            The initialized client instance.
        """
        load_dotenv()
        api_key = os.getenv("API_KEY")
        if not api_key:
            raise ValueError("API key not found. Please check your .env file.")
        return genai.Client(api_key=api_key)

    def create_history_table_db(self):
        request = "CREATE TABLE IF NOT EXISTS question_history (id INTEGER PRIMARY KEY AUTOINCREMENT, question TEXT, answer TEXT)"
        self.cursor.execute(request)
        request = "CREATE TABLE IF NOT EXISTS prompt_history (id INTEGER PRIMARY KEY AUTOINCREMENT, prompt TEXT, response TEXT)"
        self.cursor.execute(request)
        self.my_connexion.commit()

    def generate_text(self):
        """
        Generates a educational question based on the given theme and difficulty level.

        Prompts the user to enter a theme and a difficulty level (1-4), where 1 is easy and 4 is very difficult.
        Uses the AI model to generate a question on the specified theme and difficulty level.
        The question is varied and covers different aspects of the theme.
        The information in the question is verifiable from reliable sources but not explicitly cited.

        Returns
        -------
        str
            The generated question and its answer, or None if an error occurs.
        """
        prompt = f"Vous êtes un générateur de questions pédagogiques. Créez une question sur le thème suivant : {self.theme}. Les questions doivent être adaptées à un niveau de difficulté de [1-4], où 1 signifie facile et 4 très difficile. Assurez-vous que les questions sont variées et couvrent différents aspects du thème. Les informations doivent être vérifiables à partir de sources fiables, mais ne doivent pas être explicitement citées dans la question. Thème : {self.theme} Niveau de difficulté : {self.difficulty} Je veux que vous renvoyiez uniquement la question et la réponse, la question ne doit pas etre trop longue. tu vas devoir mettre le symbole \-*-/ pour séparer la question et la réponse et n'utilise pas de Markdown."
        try:
            response = self.client.models.generate_content(
                model=self.model, contents=prompt
            )
            response_text = response.candidates[0].content.parts[0].text
            #print("DEBUG : " + response_text)
            response_text = response_text.split("\-*-/")
            request = f"INSERT INTO question_history (question, answer) VALUES (?,?)"
            self.cursor.execute(request, (response_text[0], response_text[1]))
            self.my_connexion.commit()
            return response_text[0]
        except Exception as e:
            print(f"An error occurred in generate_text: {e}")
            return None

    def next_question(self):
        """
        Generates a new question similar to the last one in the history.

        This method retrieves the last question from the question history, prompts the AI model to generate a similar question,
        and then stores the new question and its answer in the database.

        Returns
        -------
        None
        """
        request = f"SELECT question FROM question_history WHERE id = (SELECT MAX(id) FROM question_history)"
        self.cursor.execute(request)
        last_question = self.cursor.fetchall()
        prompt = f"Donne moi une question similaire à celle-ci en veillant à ce quelles soient différentes: {last_question} toujours sur le thème: {self.theme} et de difficulté: {self.difficulty}, tu vas devoir mettre le symbole \-*-/ pour séparer la question et la réponse. veille à ce que les questions et les réponses que tu donnes soient correctes et vérifiables. je veux uniquement la question et sa réponse, rien d'autre de ta part: de la forme question \-*-/ réponse. "
        try:
            response = self.client.models.generate_content(
                model=self.model, contents=prompt)
            response_text = response.candidates[0].content.parts[0].text
            response_text = response_text.split("\-*-/")
            response_text[0] = response_text[0].replace("\n", "")
            response_text[1] = response_text[1].replace("\n", "")
            request = f"INSERT INTO prompt_history (prompt, response) VALUES (?,?)"
            self.cursor.execute(request, (prompt, response_text[0]))
            request = f"INSERT INTO question_history (question, answer) VALUES (?,?)"
            self.cursor.execute(request, (response_text[0], response_text[1]))
            self.my_connexion.commit()
            # response_text[1]
            return
        except Exception as e:
            print(f"An error occurred in next_question: {e}")
            return None
    
    def get_question(self, id):
        """
        Retrieves the question at the specified index from the database.

        Parameters
        ----------
        round_number : int
            The index of the question to retrieve from the question history.

        Returns
        -------
        str
            The question at the specified index.
        """

        print("getting question number ", id)

        request = f"SELECT question FROM question_history WHERE id = ?;"
        self.cursor.execute(request, (str(id),))
        question = self.cursor.fetchone()
        print(question)
        if  question != None:
            return question[0]
        else : return None
        

    def answer(self, answer, ip_player, id_question):
        """
        Evaluates the given answer against the last question in the history.

        Parameters
        ----------
        answer : str
            The answer provided by the user.
        ip_player : str
            The IP address of the player.

        Returns
        -------
        str
            The evaluation score out of 4, where 4 is the highest score and 0 is the lowest.
        """

        print(f"answer to question {id_question} from {ip_player} : {answer}")

        connection = sqlite3.connect("log.db")
        cursor = connection.cursor()
        request = f"SELECT question FROM question_history WHERE id = ?"
        cursor.execute(request, (id_question,))
        question = cursor.fetchone()
        if question != None: 
            question = question[0]
        request = f"SELECT answer FROM question_history WHERE id = ?"
        cursor.execute(request, (id_question,))
        ans = cursor.fetchone()
        if ans != None: ans = ans[0]
        prompt = f"Est-ce que la réponse suivante est correcte: {answer}. par rapport à la question : {question} et ta reponse correct: {ans}, tu vas devoir mettre le symbole \-*-/ pour séparer la réponse et la réponse correcte. revoie moi uniquement la note sur 4 uniquement où 4 est la meilleure note et 0 la pire, renvoie moi 0 si la réponse est incorrecte, 1 si c'est pas mal mais pas top, 2 si c'est bien mais pas parfait, 3 si c'est presque parfait, 4 si c'est parfait, assure toi de la pertinence de la réponse du joueur afin de créer une correction précise. revoie moi uniquement la note."
        #try:
        response = self.client.models.generate_content(
            model=self.model, contents=prompt)
        response_text = response.candidates[0].content.parts[0].text
        response_text = response_text.split("\-*-/")
        return add_point(response_text[0], ip_player)
        #except Exception as e:
        #    print(f"An error occurred in answer: {e}")



        
#premier_test = ia("gemini-2.0-flash", theme, difficulty)
# print(premier_test.new_question(1))
# print(premier_test.generate_text())
# print(premier_test.next_question())
# print(premier_test.answer("test", "127.0.0.1"))
