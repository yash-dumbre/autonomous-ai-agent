import os

from dotenv import load_dotenv
from langchain_ollama import OllamaLLM

load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME", "qwen2.5:1.5b")

llm = OllamaLLM(
    model=MODEL_NAME,
    temperature=0.3
)