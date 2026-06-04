import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

class GroqLLM:

    def __init__(self):
        load_dotenv()

    def get_llm(self):
        api_key = os.getenv("GROQ_API_KEY")

        return ChatGroq(
            api_key=api_key,
            model="llama-3.1-8b-instant"
        )
