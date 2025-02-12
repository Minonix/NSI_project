class question:
    """
    Represents a question with its attributes.

    Attributes:
        id (int): The unique identifier of the question.
        question (str): The text of the question.
        choice (list): A list of possible choices for the question.
        answers (list): A list of correct answers for the question.
        difficulty (str): The difficulty level of the question.
    """

    def __init__(self, id, question, choice, answers, difficulty):
        self.id = id
        self.question = question
        self.choice = choice
        self.answers = answers
        self.difficulty = difficulty