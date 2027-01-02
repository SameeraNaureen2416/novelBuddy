from studybuddy.kb import build_index, get_retriever

store = build_index()

question = "Explain Machine Learning and its stages."

# Test 1: Similarity search with k=2
print("\n========== SIMILARITY SEARCH: k=2 ==========")

retriever_2 = get_retriever(store, k=2)

results_2 = retriever_2.invoke(question)

for i, doc in enumerate(results_2, 1):
    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:200])


# Test 2: Similarity search with k=6
print("\n========== SIMILARITY SEARCH: k=6 ==========")

retriever_6 = get_retriever(store, k=6)

results_6 = retriever_6.invoke(question)

for i, doc in enumerate(results_6, 1):
    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:200])


# Test 3: MMR search with k=4
print("\n========== MMR SEARCH: k=4 ==========")

mmr_retriever = get_retriever(
    store,
    k=4,
    search_type="mmr"
)

mmr_results = mmr_retriever.invoke(question)

for i, doc in enumerate(mmr_results, 1):
    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:200])

