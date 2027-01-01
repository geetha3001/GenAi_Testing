
from pathlib import Path

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from app.chunking import split_documents


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Vector database path
VECTORSTORE_DIR = BASE_DIR / "vectorstore"


# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# Load existing vector database
vectorstore = Chroma(
    collection_name="college_assistant",
    persist_directory=str(VECTORSTORE_DIR),
    embedding_function=embeddings
)


# Create retriever
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)


# Test retrieval
if __name__ == "__main__":

    query = "What is the annual fee for CSE?"

    results = retriever.invoke(query)

    print("User Question:", query)

    print("\nRetrieved Documents:")

    for i, doc in enumerate(results):

        print(f"\nDocument {i+1}")
        print(doc.page_content)
        print("Metadata:", doc.metadata)
