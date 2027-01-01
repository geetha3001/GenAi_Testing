
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.ingestion import load_documents


def split_documents():

    # Load documents
    documents = load_documents()

    # Initialize text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    # Split documents
    chunks = text_splitter.split_documents(documents)

    return chunks


if __name__ == "__main__":

    chunks = split_documents()

    print("Total chunks:", len(chunks))
