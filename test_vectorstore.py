from studybuddy.kb import build_index, get_retriever

# Build or load the knowledge base
store = build_index()

print("\nTotal documents in vector store:", store._collection.count())

# Normal semantic search
retriever = get_retriever(store, k=4)

question = "How are Large Language Models trained?"

results = retriever.invoke(question)

print("\nQUESTION:", question)

for i, doc in enumerate(results, 1):
    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:200])

