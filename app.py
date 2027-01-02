import streamlit as st

from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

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
from studybuddy.rag import rag_chain, retriever


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# SESSION STATE
# ==========================================

if "history" not in st.session_state:
    st.session_state.history = [
        SystemMessage(content=PERSONA)
    ]

if "notes_loaded" not in st.session_state:
    st.session_state.notes_loaded = False

if "documents" not in st.session_state:
    st.session_state.documents = []

if "quiz_result" not in st.session_state:
    st.session_state.quiz_result = None


# ==========================================
# HEADER
# ==========================================

st.title("🎓 StudyBuddy AI")

st.caption(
    "Your AI-powered study companion | Learn smarter, not harder!"
)

st.divider()


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("📚 StudyBuddy")

mode = st.sidebar.radio(
    "Choose your learning mode:",
    [
        "Chat",
        "Explain",
        "Flashcards",
        "Quiz",
        "Summarise My Notes",
        "Ask My Notes"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "StudyBuddy helps you understand concepts, "
    "prepare for exams and learn using AI."
)


# ==========================================
# 1. CHAT MODE
# ==========================================

if mode == "Chat":

    st.header("💬 Chat with StudyBuddy")

    st.write(
        "Ask anything! StudyBuddy will help you understand it."
    )

    if st.button("🗑️ Clear Conversation"):

        st.session_state.history = [
            SystemMessage(content=PERSONA)
        ]

        st.rerun()

    # Display previous messages
    for message in st.session_state.history:

        if isinstance(message, HumanMessage):

            with st.chat_message("user"):
                st.write(message.content)

        elif isinstance(message, AIMessage):

            with st.chat_message("assistant"):
                st.write(message.content)

    # Chat input
    user_input = st.chat_input("Ask StudyBuddy anything...")

    if user_input:

        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):

            with st.spinner("StudyBuddy is thinking..."):

                # Correct argument order from chat.py
                response = chat(
                    st.session_state.history,
                    user_input
                )

                st.write(response)


# ==========================================
# 2. EXPLAIN MODE
# ==========================================

elif mode == "Explain":

    st.header("📖 Explain a Concept")

    topic = st.text_input(
        "Enter the topic you want to understand:"
    )

    level = st.selectbox(
        "Choose your learning level:",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

    if st.button("Explain Topic"):

        if topic.strip():

            with st.spinner("Preparing your explanation..."):

                response = explain_chain.invoke({
                    "level": level,
                    "topic": topic
                })

                st.subheader("Your Explanation")
                st.write(response)

                with st.spinner("Preparing revision points..."):

                    revision = study_chain.invoke({
                        "topic": topic,
                        "level": level
                    })

                st.subheader("📝 Quick Revision")
                st.write(revision)

        else:

            st.warning("Please enter a topic first.")


# ==========================================
# 3. FLASHCARDS MODE
# ==========================================

elif mode == "Flashcards":

    st.header("🃏 Generate Flashcards")

    topic = st.text_input(
        "Enter a topic for flashcards:"
    )

    if st.button("Generate Flashcards"):

        if topic.strip():

            with st.spinner("Creating flashcards..."):

                st.session_state.flashcard_result = make_flashcards(topic)

        else:

            st.warning("Please enter a topic.")

    if "flashcard_result" in st.session_state:

        flashcards = st.session_state.flashcard_result

        st.subheader(f"Flashcards: {flashcards.topic}")

        for i, card in enumerate(flashcards.cards, 1):

            with st.expander(f"Flashcard {i}"):

                st.markdown(
                    f"**Question:** {card.question}"
                )

                st.markdown(
                    f"**Answer:** {card.answer}"
                )


# ==========================================
# 4. QUIZ MODE
# ==========================================

elif mode == "Quiz":

    st.header("📝 Test Your Knowledge")

    topic = st.text_input(
        "Enter a topic for your quiz:"
    )

    if st.button("Generate Quiz"):

        if topic.strip():

            with st.spinner("Preparing your quiz..."):

                st.session_state.quiz_result = make_quiz(topic)

        else:

            st.warning("Please enter a topic.")

    if st.session_state.quiz_result:

        quiz = st.session_state.quiz_result

        st.subheader(f"Quiz: {quiz.topic}")

        with st.form("quiz_form"):

            answers = {}

            for i, question in enumerate(quiz.questions):

                st.markdown(
                    f"**Q{i + 1}. {question.question}**"
                )

                answers[i] = st.radio(
                    "Choose your answer:",
                    question.options,
                    key=f"quiz_{i}",
                    index=None
                )

            submitted = st.form_submit_button("Submit Quiz")

        if submitted:

            score = 0

            for i, question in enumerate(quiz.questions):

                selected = answers[i]

                if selected is None:
                    continue

                selected_index = question.options.index(selected)

                if selected_index == question.correct_index:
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
# 5. SUMMARISE MY NOTES
# ==========================================

elif mode == "Summarise My Notes":

    st.header("📄 Summarise My Notes")

    st.write(
        "StudyBuddy loads PDF and text files from your data folder "
        "and creates simple study summaries."
    )

    if st.button("Load My Notes"):

        with st.spinner("Loading documents..."):

            try:

                st.session_state.documents = load_all("data")

                st.session_state.notes_loaded = True

                st.success(
                    f"Loaded {len(st.session_state.documents)} documents!"
                )

            except Exception as e:

                st.error(f"Error loading documents: {e}")

    if st.session_state.notes_loaded:

        documents = st.session_state.documents

        st.write(
            f"**Documents loaded:** {len(documents)}"
        )

        summary_type = st.radio(
            "Choose summarisation method:",
            [
                "Normal Summary",
                "Map-Reduce Summary"
            ]
        )

        if st.button("Generate Summary"):

            if not documents:

                st.warning("No documents were found.")

            else:

                text = "\n\n".join(
                    doc.page_content
                    for doc in documents
                )

                if not text.strip():

                    st.warning("Your documents contain no text.")

                else:

                    with st.spinner("Summarising your notes..."):

                        try:

                            if summary_type == "Normal Summary":

                                summary = summarise_chain.invoke({
                                    "text": text[:8000]
                                })

                            else:

                                summary = summarise_map_reduce(text)

                            st.subheader("📚 Your Summary")
                            st.write(summary)

                        except Exception as e:

                            st.error(f"Summarisation error: {e}")


# ==========================================
# 6. ASK MY NOTES (RAG) - DAY 11
# ==========================================

elif mode == "Ask My Notes":

    st.header("🔍 Ask My Notes")

    st.write(
        "Ask questions about your documents. "
        "StudyBuddy will retrieve relevant information "
        "and answer using your notes."
    )

    st.info(
        "StudyBuddy uses your ChromaDB knowledge base "
        "to find information from your documents."
    )

    question = st.text_input(
        "What would you like to know?",
        placeholder="Example: What is Machine Learning?"
    )

    if st.button("Find Answer"):

        if question.strip():

            try:

                with st.spinner("Searching your notes..."):

                    # Retrieve relevant document chunks
                    source_docs = retriever.invoke(question)

                    # Generate answer using RAG
                    response = rag_chain.invoke(question)

                st.subheader("💡 StudyBuddy's Answer")

                st.write(response)

                # Show retrieved source documents
                with st.expander("📄 View Retrieved Sources"):

                    if source_docs:

                        for i, doc in enumerate(source_docs, 1):

                            st.markdown(f"**Source {i}**")

                            st.write(
                                "File:",
                                doc.metadata.get(
                                    "source",
                                    "Unknown source"
                                )
                            )

                            st.write(
                                "Page:",
                                doc.metadata.get(
                                    "page",
                                    "Not available"
                                )
                            )

                            st.write("Content:")

                            st.write(doc.page_content)

                            st.divider()

                    else:

                        st.info("No relevant source documents found.")

            except Exception as e:

                st.error(f"Error while answering your question: {e}")

        else:

            st.warning("Please enter a question.")


# ==========================================
# FOOTER
# ==========================================

st.sidebar.divider()

st.sidebar.caption(
    "🎓 StudyBuddy AI | Built with Python, LangChain, Groq and Streamlit"
)