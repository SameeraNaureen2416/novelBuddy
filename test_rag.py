from studybuddy.rag import rag_chain

questions = [
    "What is Artificial Intelligence?",
    "What is Machine Learning?",
    "What is Deep Learning?",
    "What are the stages of the Machine Learning pipeline?",
    "What is overfitting?",
    "Who invented the telephone?",
    "What is the capital of Mars?"
]

for question in questions:

    print("\n" + "=" * 60)
    print("QUESTION:", question)

    answer = rag_chain.invoke(question)

    print("\nANSWER:")
    print(answer)
    print("=" * 60)