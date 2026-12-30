from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings

# Load documents
docs = load_all("data")

# Split documents
chunks = split_docs(docs)

print("Original documents:", len(docs))
print("Total chunks:", len(chunks))
print("First chunk:")
print(chunks[0].page_content[:200])

# Generate embeddings
embeddings = get_embeddings()

vectors = embeddings.embed_documents([
    "Artificial Intelligence is transforming technology.",
    "Machine Learning learns patterns from data."
])

print("\nEmbeddings generated:", len(vectors))
print("Vector dimensions:", len(vectors[0]))

