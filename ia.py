import os
from google import genai
from dotenv import load_dotenv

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

    def __init__(self, model):
        self.model = model
        self.client = self._initialize_client()
        self.history = []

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

    def get_history(self):
        """
        Returns the history of prompts and responses.

        Returns
        -------
        list
            A list of dictionaries containing the prompts and responses.
        """
        return self.history

    def get_client(self):
        """
        Returns the client instance.

        Returns
        -------
        genai.Client
            The client instance.
        """
        return self.client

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
        theme = input("Enter the theme: ")
        difficulty = input("Enter the difficulty level (1-4): ")
        prompt = f"You are an educational question generator. Create a question on the following theme: {theme}. The questions should be adapted to a difficulty level of [1-4], where 1 is easy and 4 is very difficult. Make sure the questions are varied and cover different aspects of the theme. The information should be verifiable from reliable sources, but should not be explicitly cited in the question. Theme: {theme} Difficulty Level: {difficulty} I want you to return only the question and the answer."
        try:
            response = self.client.models.generate_content(
                model=self.model, contents=prompt
            )
            response_text = response.candidates[0].content.parts[0].text
            self.history.append({"prompt": prompt, "response": response_text})
            return response_text
        except Exception as e:
            print(f"An error occurred: {e}")
            return None



premier_test = ia("gemini-2.0-flash")
print(premier_test.generate_text())
