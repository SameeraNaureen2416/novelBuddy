
import streamlit as st

from studybuddy.chat import chat, PERSONA
from studybuddy.chains import (
    explain_chain,
    study_chain,
    make_flashcards,
    make_quiz,
    summarise_chain,
    summarise_map_reduce
)
from studybuddy.loaders import load_all


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("📚 StudyBuddy AI")
st.sidebar.write("Your personal AI study assistant.")

mode = st.sidebar.selectbox(
    "Choose a feature",
    [
        "Chat",
        "Explain",
        "Flashcards",
        "Quiz",
        "Summarise My Notes"
    ]
)


# ==========================================
# 1. CHAT
# ==========================================

if mode == "Chat":

    st.title("💬 StudyBuddy Chat")

    st.write("Chat with your AI study assistant.")

    if "history" not in st.session_state:
        st.session_state.history = []

    if "messages" not in st.session_state:
        st.session_state.messages = []

    st.info(f"Current persona: {PERSONA}")

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User input
    user_input = st.chat_input("Ask me anything...")

    if user_input:

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):

            with st.spinner("StudyBuddy is thinking..."):

                response = chat(
                    user_input,
                    st.session_state.history
                )

                st.markdown(response)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })


# ==========================================
# 2. EXPLAIN
# ==========================================

elif mode == "Explain":

    st.title("📖 Learn Something New")

    topic = st.text_input(
        "Enter a topic",
        placeholder="Example: Machine Learning"
    )

    level = st.selectbox(
        "Choose difficulty level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("Explain Topic"):

        if not topic.strip():

            st.warning("Please enter a topic.")

        else:

            with st.spinner("Preparing your explanation..."):

                explanation = explain_chain.invoke({
                    "topic": topic,
                    "level": level
                })

            st.subheader("Your Explanation")
            st.markdown(explanation)

            with st.spinner("Preparing revision points..."):

                revision = study_chain.invoke({
                    "topic": topic,
                    "level": level
                })

            st.subheader("📝 Quick Revision")
            st.markdown(revision)


# ==========================================
# 3. FLASHCARDS
# ==========================================

elif mode == "Flashcards":

    st.title("🃏 AI Flashcards")

    topic = st.text_input(
        "Enter a topic for flashcards",
        placeholder="Example: Python Programming"
    )

    if st.button("Generate Flashcards"):

        if not topic.strip():

            st.warning("Please enter a topic.")

        else:

            with st.spinner("Creating flashcards..."):

                flashcards = make_flashcards(topic)

            st.subheader(f"Flashcards: {flashcards.topic}")

            for i, card in enumerate(flashcards.cards, start=1):

                with st.expander(f"Card {i}: {card.question}"):

                    st.write("**Answer:**")
                    st.write(card.answer)


# ==========================================
# 4. QUIZ
# ==========================================

elif mode == "Quiz":

    st.title("📝 Test Your Knowledge")

    topic = st.text_input(
        "Enter a quiz topic",
        placeholder="Example: Artificial Intelligence"
    )

    if st.button("Generate Quiz"):

        if not topic.strip():

            st.warning("Please enter a topic.")

        else:

            with st.spinner("Preparing your quiz..."):

                quiz = make_quiz(topic)

            st.session_state.quiz = quiz
            st.session_state.quiz_answers = {}

    # Display generated quiz
    if "quiz" in st.session_state:

        quiz = st.session_state.quiz

        st.subheader(f"Quiz: {quiz.topic}")

        with st.form("quiz_form"):

            for i, question in enumerate(
                quiz.questions
            ):

                st.write(
                    f"**Question {i + 1}: {question.question}**"
                )

                answer = st.radio(
                    "Choose your answer:",
                    question.options,
                    key=f"quiz_question_{i}",
                    index=None
                )

                st.session_state.quiz_answers[i] = answer

            submitted = st.form_submit_button(
                "Submit Quiz"
            )

        if submitted:

            score = 0

            for i, question in enumerate(
                quiz.questions
            ):

                selected_answer = (
                    st.session_state.quiz_answers.get(i)
                )

                if selected_answer is None:

                    continue

                correct_answer = question.options[
                    question.correct_index
                ]

                if selected_answer == correct_answer:
                    score += 1

            total = len(quiz.questions)

            st.subheader("🏆 Quiz Results")

            st.write(f"Your score: {score}/{total}")

            if total:
                percentage = score / total * 100

                st.progress(percentage / 100)

                st.write(f"Percentage: {percentage:.2f}%")

            if score == total:
                st.success("Excellent! All answers are correct.")

            else:
                st.info("Good effort! Keep practising.")


# ==========================================
# 5. SUMMARISE MY NOTES - DAY 8
# ==========================================

elif mode == "Summarise My Notes":

    st.title("📚 Summarise My Notes")

    st.write(
        "StudyBuddy loads PDF and text files from your data folder "
        "and creates simple study summaries."
    )

    st.info(
        "Place your PDF and TXT files inside the project's data folder."
    )

    method = st.selectbox(
        "Choose summarisation method",
        ["Stuff", "Map-Reduce"]
    )

    if st.button("Load and Summarise"):

        with st.spinner("Loading your documents..."):

            documents = load_all("data")

        if not documents:

            st.warning(
                "No PDF or text documents found in the data folder."
            )

        else:

            st.success(
                f"Successfully loaded {len(documents)} document(s)."
            )

            with st.expander("View document information"):

                for i, doc in enumerate(documents, start=1):

                    st.write(f"**Document {i}**")

                    st.write("Metadata:", doc.metadata)

                    st.write(
                        "Characters:",
                        len(doc.page_content)
                    )

            text = "\n\n".join(
                doc.page_content
                for doc in documents
            )

            if not text.strip():

                st.warning("The loaded documents contain no text.")

            else:

                try:

                    with st.spinner(
                        "StudyBuddy is generating your summary..."
                    ):

                        if method == "Stuff":

                            summary = summarise_chain.invoke({
                                "text": text[:8000]
                            })

                        else:

                            summary = summarise_map_reduce(text)

                    st.subheader("✨ Your Study Summary")

                    st.markdown(summary)

                except Exception as error:

                    st.error(
                        "Something went wrong while generating "
                        "the summary."
                    )

                    st.write(str(error))


# ==========================================
# FOOTER
# ==========================================

st.sidebar.divider()

st.sidebar.caption(
    "StudyBuddy AI | Built with Python, LangChain, Groq and Streamlit"
)
