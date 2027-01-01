 
from pathlib import Path
from langchain_core.documents import Document


def load_documents():

    documents = []

    # Get project root directory
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Data folder path
    data_path = BASE_DIR / "data"

    if not data_path.exists():
        raise FileNotFoundError("Data folder not found!")

    # Load text files
    for file_path in data_path.glob("*.txt"):

        text = file_path.read_text(encoding="utf-8")

        if text.strip():

            doc = Document(
                page_content=text,
                metadata={
                    "source": file_path.name,
                    "file_type": "txt",
                    "author": "RT",
                    "created_at": "2026-12-30"
                }
            )

            documents.append(doc)

    return documents


if __name__ == "__main__":

    docs = load_documents()

    print("Total documents:", len(docs))

    for doc in docs:
        print("Source:", doc.metadata["source"])
        print("Content:", doc.page_content[:100])
