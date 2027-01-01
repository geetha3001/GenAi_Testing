
from pathlib import Path

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from chunking import split_documents


# Get project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Vector database location
VECTORSTORE_DIR = BASE_DIR / "vectorstore"


# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# Load chunks
chunks = split_documents()


# Store vectors in ChromaDB
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=str(VECTORSTORE_DIR),
    collection_name="college_assistant"
)


print("Total chunks stored:", len(chunks))
print("Vector database created successfully!")
