import os
import openai
from dotenv import load_dotenv
import question

class ia:
    def __init__(self, model):
        self.model = model