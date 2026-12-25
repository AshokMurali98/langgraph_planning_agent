
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model_name=os.getenv("MODEL_NAME", "gpt-4o"),
    temperature=0
)

MAX_REPLANS = 2
