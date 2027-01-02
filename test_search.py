from studybuddy.kb import build_index, get_retriever

# Load existing knowledge base
store = build_index()

questions = [
    "What is Artificial Intelligence?",
    "What is the difference between Machine Learning and Deep Learning?",
    "How are Large Language Models trained?",
    "What are the stages of the Machine Learning pipeline?",
    "What is overfitting in Machine Learning?"
]

retriever = get_retriever(store, k=3)

for question in questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    results = retriever.invoke(question)

    for i, doc in enumerate(results, 1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Content:", doc.page_content[:250])

