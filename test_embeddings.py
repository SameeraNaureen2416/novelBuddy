import numpy as np
from itertools import combinations
from langchain_huggingface import HuggingFaceEmbeddings

# Six sentences: three related to AI and three unrelated
sentences = [
    "Artificial intelligence enables machines to perform intelligent tasks.",
    "Machine learning allows computers to learn from data.",
    "Deep learning uses neural networks to learn complex patterns.",
    "Cooking requires ingredients and proper preparation.",
    "Plants need sunlight and water to grow.",
    "The solar system contains planets and stars."
]

# Load a free local embedding model
emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Convert sentences into numerical vectors
vectors = emb.embed_documents(sentences)

print("Total embeddings generated:", len(vectors))
print("Vector dimensions:", len(vectors[0]))

# Calculate cosine similarity
def cosine(x, y):
    return np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y))

print("\nCOSINE SIMILARITY SCORES")
print("-" * 70)

for i, j in combinations(range(len(sentences)), 2):
    score = cosine(vectors[i], vectors[j])

    print(f"\nSentence {i + 1}: {sentences[i]}")
    print(f"Sentence {j + 1}: {sentences[j]}")
    print(f"Similarity: {score:.4f}")

