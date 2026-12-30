# Day 9 – Split Text and Turn It Into Embeddings
**Date:** 29 December 2026

## What I Learned

Today I learned how to prepare documents for a Retrieval-Augmented Generation (RAG) knowledge base.

### 1. Text Chunking
- Large documents are split into smaller pieces called chunks.
- Smaller chunks make searching and retrieving relevant information easier.
- Used LangChain's `RecursiveCharacterTextSplitter`.

### 2. Chunk Size and Overlap
- Chunk size controls the maximum size of each text chunk.
- Overlap preserves some context between consecutive chunks.
- Tested different chunk sizes with an overlap of 200 characters.

| Chunk Size | Number of Chunks |
|---|---:|
| 300 | 261 |
| 1000 | 36 |
| 2000 | 20 |

**Selected configuration:** 1000 characters with 200-character overlap.

This provides a reasonable balance between smaller searchable chunks and retaining enough context.

### 3. Embeddings
- Embeddings represent text as numerical vectors.
- Used the Hugging Face model `sentence-transformers/all-MiniLM-L6-v2`.
- Each embedding contains 384 dimensions.
- Generated embeddings locally using `HuggingFaceEmbeddings`.

### 4. Cosine Similarity
Cosine similarity measures how close two text embeddings are in terms of direction.

Higher scores generally indicate more semantic similarity. It is not a percentage.

## Experiments and Results

### Chunking experiment
- Documents loaded: 13
- Chunks with size 300: 261
- Chunks with size 1000: 36
- Chunks with size 2000: 20

### Embedding experiment

Generated embeddings for six sentences and compared all 15 pairs.

| Sentence Pair | Similarity |
|---|---:|
| AI – Machine Learning | 0.6758 |
| AI – Deep Learning | 0.4841 |
| AI – Cooking | 0.1076 |
| AI – Plants | 0.0776 |
| AI – Solar System | 0.1931 |
| Machine Learning – Deep Learning | 0.5467 |
| Machine Learning – Cooking | 0.0826 |
| Machine Learning – Plants | 0.0930 |
| Machine Learning – Solar System | 0.2141 |
| Deep Learning – Cooking | 0.0822 |
| Deep Learning – Plants | 0.0655 |
| Deep Learning – Solar System | 0.0906 |
| Cooking – Plants | 0.2361 |
| Cooking – Solar System | 0.0081 |
| Plants – Solar System | 0.3017 |

**Interesting observation:** Plants and Solar System received a similarity score of 0.3017, despite discussing different topics. This showed me that embedding similarity is not always an exact measure of whether two topics are related.

## Files Created

- `studybuddy/kb.py` – Functions for splitting documents and generating embeddings.
- `test_chunking.py` – Tested different chunk sizes.
- `test_embeddings.py` – Generated embeddings and calculated cosine similarity.
- `test_kb.py` – Tested document loading, chunking and embedding generation.

## Key Takeaway

I now understand how documents can be split into chunks and converted into embeddings. These are important building blocks for creating a searchable knowledge base and implementing Retrieval-Augmented Generation (RAG).

**Day 9 completed!**
