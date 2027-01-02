# Day 10 – Vector Stores and Retrievers
**Date:** 30/12/2026

## What I Learned

- Vector stores keep document chunks and their embeddings for efficient semantic search.
- ChromaDB can store vectors locally.
- Semantic search finds information based on meaning rather than exact keywords.
- Retrievers return the most relevant document chunks for a question.
- The `k` parameter controls how many chunks are retrieved.
- MMR (Maximum Marginal Relevance) balances relevance and diversity.

## Implementation

Updated `studybuddy/kb.py` with:

- `build_index()` – creates and saves the Chroma vector database.
- `get_retriever()` – creates a retriever for semantic search.
- Used Hugging Face `all-MiniLM-L6-v2` for embeddings.
- Added `chroma_db/` to `.gitignore` to keep the local database out of GitHub.

## Knowledge Base

- Original documents loaded: 13
- Chunks indexed: 36
- Vector store: ChromaDB
- Persistence directory: `./chroma_db`

The indexing function checks whether the collection is empty before adding documents, preventing duplicate indexing when the script is run again.

## Five Semantic Search Questions

| Question | Retrieved Result |
|---|---|
| What is Artificial Intelligence? | Relevant AI definition from `sample_notes.txt` |
| Difference between ML and DL? | Introductory ML/DL content; partially relevant |
| How are LLMs trained? | Related deep learning content; partially relevant |
| Stages of ML pipeline? | Relevant pipeline content from `ai_notes.pdf`, page 9 |
| What is overfitting? | Relevant overfitting content from `ai_notes.pdf`, page 8 |

At least four searches returned useful related passages.

## Retriever Comparison

Test question: "Explain Machine Learning and its stages."

| Method | Results | Observation |
|---|---:|---|
| Similarity Search (k=2) | 2 | Focused results, both from page 9 |
| Similarity Search (k=6) | 6 | More context, with some less relevant passages |
| MMR (k=4) | 4 | More diverse results from different pages and sources |

### Key Takeaway

- Smaller k values provide focused results.
- Larger k values provide more context but can introduce irrelevant information.
- MMR helps reduce repetitive results by selecting diverse passages while maintaining relevance.

## Files Created or Updated

- `studybuddy/kb.py`
- `test_vectorstore.py`
- `test_search.py`
- `test_retrievers.py`
- `.gitignore`
- `Daily/day10.md`

## Final Outcome

Successfully created a persistent local Chroma vector database, indexed 36 document chunks, and tested semantic search using similarity retrieval and MMR.
