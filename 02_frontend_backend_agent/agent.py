
"""agent.py - AI part of the application."""

from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load .env from the frontend project folder
env_path = (
    Path(__file__).resolve().parent.parent
    / "02_fastapi_production"
    / ".env"
)

load_dotenv(dotenv_path=env_path, override=True)

# Initialize the LLM
llm = ChatOpenAI(model="gpt-4o-mini")


def run_agent(query: str):
    response = llm.invoke(query)
    return response.content


if __name__ == "__main__":
    print(run_agent("What is FastAPI used for? Answer in one sentence."))
