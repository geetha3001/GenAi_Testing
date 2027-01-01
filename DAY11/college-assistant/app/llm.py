
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

# Test LLM
if __name__ == "__main__":

    response = llm.invoke(
        "What is Artificial Intelligence? Explain in two lines."
    )

    print("LLM Response:")
    print(response.content)