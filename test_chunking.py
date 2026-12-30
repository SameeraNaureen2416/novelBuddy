from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all

docs = load_all("data")

print("Total documents loaded:", len(docs))
print("-" * 50)

for size in [300, 1000, 2000]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    print(f"\nChunk size: {size}")
    print("Total chunks:", len(chunks))

    if chunks:
        print("First chunk:")
        print(chunks[0].page_content[:200])

        print("\nLast part of first chunk:")
        print(chunks[0].page_content[-100:])

