
# studybuddy/chains.py

import time

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# Shared language model
llm = get_llm()


# ==========================================
# DAY 4: EXPLANATION AND REVISION CHAINS
# ==========================================

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful teacher. Use simple examples."),
    ("human", "Explain {topic} at a {level} level.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


revision_prompt = ChatPromptTemplate.from_messages([
    ("system", "Create exactly three short revision points."),
    ("human", "Create revision points from this explanation:\n{text}")
])

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


# ==========================================
# DAY 5: FLASHCARDS AND QUIZZES
# ==========================================

def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)

    return card_maker.invoke(
        f"Create exactly 5 beginner flashcards about {topic}. "
        "Use short questions and correct one-line answers."
    )


def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)

    return quiz_maker.invoke(
        f"Create exactly 3 multiple-choice questions about {topic}. "
        "Give 4 distinct options per question and exactly one "
        "correct answer. Set correct_index to the zero-based "
        "index of the correct option (0, 1, 2, or 3)."
    )


def display_flashcards(topic):
    flashcards = make_flashcards(topic)

    print("\n===== FLASHCARDS =====")
    print("Topic:", flashcards.topic)

    for i, card in enumerate(flashcards.cards, start=1):
        print(f"\nCard {i}")
        print("Q:", card.question)
        print("A:", card.answer)


def run_quiz(topic):
    quiz = make_quiz(topic)
    score = 0

    print("\n===== QUIZ =====")
    print("Topic:", quiz.topic)

    for i, q in enumerate(quiz.questions, start=1):
        print(f"\nQuestion {i}: {q.question}")

        for j, option in enumerate(q.options, start=1):
            print(f"{j}. {option}")

        while True:
            answer = input("Enter your answer (1-4): ").strip()

            if answer in ["1", "2", "3", "4"]:
                break

            print("Please enter a number from 1 to 4.")

        if int(answer) - 1 == q.correct_index:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")
            print("Correct answer:", q.options[q.correct_index])

    print("\n===== QUIZ RESULTS =====")
    print(f"Final Score: {score}/{len(quiz.questions)}")

    if quiz.questions:
        percentage = score / len(quiz.questions) * 100
        print(f"Percentage: {percentage:.2f}%")


# ==========================================
# DAY 8: STUFF SUMMARISATION
# ==========================================

summarise_prompt = ChatPromptTemplate.from_template(
    """
    You are StudyBuddy, a helpful study assistant.

    Summarise the following document for a college student.

    Instructions:
    - Use simple English.
    - Give 5 to 7 important bullet points.
    - Include the main concepts and important details.
    - Avoid unnecessary information.
    - Only use information from the provided document.

    Document:
    {text}
    """
)

summarise_chain = (
    summarise_prompt
    | llm
    | StrOutputParser()
)


# ==========================================
# DAY 8: MAP-REDUCE SUMMARISATION
# ==========================================

map_prompt = ChatPromptTemplate.from_template(
    """
    Summarise this section of a document.

    Instructions:
    - Use simple English.
    - Keep the important information.
    - Use short bullet points.
    - Only use information from this section.

    Document section:
    {text}
    """
)

map_chain = map_prompt | llm | StrOutputParser()


reduce_prompt = ChatPromptTemplate.from_template(
    """
    You are StudyBuddy, a helpful study assistant.

    Combine the following section summaries into one complete summary.

    Instructions:
    - Use simple English.
    - Include the most important concepts.
    - Remove repeated information.
    - Organise the result into clear bullet points.

    Section summaries:
    {text}
    """
)

reduce_chain = reduce_prompt | llm | StrOutputParser()


def summarise_map_reduce(text):
    """Summarise a long document using Map-Reduce."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=200
    )

    chunks = splitter.split_text(text)

    if not chunks:
        return "No document content found to summarise."

    print(f"\nTotal chunks created: {len(chunks)}")

    summaries = []

    # Map: summarise each chunk separately
    for i, chunk in enumerate(chunks, start=1):
        print(f"\nSummarising chunk {i}/{len(chunks)}...")

        summary = map_chain.invoke({"text": chunk})
        summaries.append(summary)

        # Space out API requests to reduce Groq rate-limit errors
        if i < len(chunks):
            time.sleep(15)

    # Reduce: combine all section summaries
    print("\nCombining section summaries...")

    combined_summaries = "\n\n".join(summaries)

    final_summary = reduce_chain.invoke({
        "text": combined_summaries
    })

    return final_summary


# ==========================================
# TEST EXISTING FLASHCARD AND QUIZ FEATURES
# ==========================================

if __name__ == "__main__":
    topic = input("Enter a topic: ").strip() or "Prompt Engineering"

    display_flashcards(topic)
    run_quiz(topic)
