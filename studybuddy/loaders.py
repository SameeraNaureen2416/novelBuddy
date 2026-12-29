
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    WebBaseLoader
)


def load_all(folder="data"):
    """Load every PDF and TXT file from a folder."""
    documents = []
    folder_path = Path(folder)

    if not folder_path.exists():
        print(f"Folder not found: {folder}")
        return documents

    for file_path in sorted(folder_path.glob("*.pdf")):
        loader = PyPDFLoader(str(file_path))
        documents.extend(loader.load())

    for file_path in sorted(folder_path.glob("*.txt")):
        loader = TextLoader(str(file_path), encoding="utf-8")
        documents.extend(loader.load())

    return documents


def load_webpage(url):
    """Load content from a webpage."""
    loader = WebBaseLoader(url)
    return loader.load()


if __name__ == "__main__":
    docs = load_all("data")

    print(f"\nLocal documents loaded: {len(docs)}")

    for doc in docs:
        print("\nMetadata:", doc.metadata)
        print("Content:", doc.page_content[:200])

    print("\nLoading webpage...")

    webpage_docs = load_webpage(
        "https://en.wikipedia.org/wiki/Large_language_model"
    )

    print(f"Webpage documents loaded: {len(webpage_docs)}")

    for doc in webpage_docs:
        print("\nWebpage metadata:", doc.metadata)
        print("Webpage content:", doc.page_content[:300])
