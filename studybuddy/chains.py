from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

llm = get_llm()


# Day 4: Explanation chain

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful teacher. Explain topics to a "
        "{level} learner in under 120 words."
    ),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# Day 4: Study chain

revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a study assistant. Return exactly three "
        "short, accurate revision bullet points."
    ),
    ("human", "Turn this explanation into revision points:\n\n{text}")
])

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


# Day 5: Flashcard generator

def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)

    return card_maker.invoke(
        f"Create exactly 5 beginner flashcards about {topic}. "
        "Include the topic, a short question and a correct "
        "one-line answer for each card. Avoid repeated questions."
    )


# Day 5: Quiz generator

def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)

    return quiz_maker.invoke(
        f"Create exactly 3 beginner multiple-choice questions "
        f"about {topic}. Include the topic. Each question must "
        "have 4 distinct options and exactly one correct answer. "
        "Set correct_index to the zero-based index of the "
        "correct option: 0, 1, 2, or 3."
    )


# Display flashcards

def display_flashcards(topic):
    flashcards = make_flashcards(topic)

    print("\n===== FLASHCARDS =====")
    print("Topic:", flashcards.topic)

    for i, card in enumerate(flashcards.cards, start=1):
        print(f"\nCard {i}")
        print("Q:", card.question)
        print("A:", card.answer)


# Run the interactive quiz

def run_quiz(topic):
    quiz = make_quiz(topic)
    score = 0

    print("\n===== QUIZ =====")
    print("Topic:", quiz.topic)

    for i, q in enumerate(quiz.questions, start=1):
        if not 0 <= q.correct_index <= 3:
            raise ValueError("Correct index must be between 0 and 3.")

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
    print(f"Percentage: {score / len(quiz.questions) * 100:.2f}%")


# Main program: Day 5

if __name__ == "__main__":
    topic = input("Enter a topic: ").strip() or "Prompt Engineering"

    display_flashcards(topic)
    run_quiz(topic)