import streamlit as st
from langchain_core.messages import SystemMessage

from studybuddy.chat import chat, PERSONA
from studybuddy.chains import study_chain, make_flashcards

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 StudyBuddy")
st.caption("Your AI-powered study assistant")

# Keep data when Streamlit reruns the app
if "history" not in st.session_state:
    st.session_state.history = [SystemMessage(content=PERSONA)]

if "messages" not in st.session_state:
    st.session_state.messages = []

if "explanation" not in st.session_state:
    st.session_state.explanation = ""

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

# Sidebar
with st.sidebar:
    st.header("📚 Study Tools")

    mode = st.radio("Choose a mode", ["Chat", "Explain", "Flashcards"])

    topic = st.text_input("Enter a study topic", placeholder="Python functions")

    if st.button("Explain", use_container_width=True):
        if not topic.strip():
            st.warning("Enter a topic first.")
        else:
            try:
                with st.spinner("Preparing explanation..."):
                    st.session_state.explanation = study_chain.invoke(
                        {"topic": topic, "level": "Beginner"}
                    )
                st.success("Select Explain above to view the result.")
            except Exception as e:
                st.error(f"Could not explain the topic: {e}")

    if st.button("Flashcards", use_container_width=True):
        if not topic.strip():
            st.warning("Enter a topic first.")
        else:
            try:
                with st.spinner("Generating flashcards..."):
                    st.session_state.flashcards = make_flashcards(topic)
                st.success("Select Flashcards above to view the cards.")
            except Exception as e:
                st.error(f"Could not generate flashcards: {e}")

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.history = [SystemMessage(content=PERSONA)]
        st.session_state.messages = []
        st.rerun()

# Chat mode
if mode == "Chat":
    st.subheader("💬 Chat with StudyBuddy")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask me anything you're studying"):
        with st.chat_message("user"):
            st.markdown(prompt)

        try:
            with st.spinner("Thinking..."):
                reply, updated_history = chat(
                    st.session_state.history.copy(), prompt
                )

            st.session_state.history = updated_history
            st.session_state.messages.append(
                {"role": "user", "content": prompt}
            )
            st.session_state.messages.append(
                {"role": "assistant", "content": reply}
            )

            with st.chat_message("assistant"):
                st.markdown(reply)
        except Exception as e:
            st.error(f"Could not get a reply: {e}")

# Explain mode
elif mode == "Explain":
    st.subheader("📝 Topic Explanation")
    if st.session_state.explanation:
        st.markdown(st.session_state.explanation)
    else:
        st.info("Enter a topic and click Explain in the sidebar.")

# Flashcards mode
elif mode == "Flashcards":
    st.subheader("🗂️ Study Flashcards")
    cards = st.session_state.flashcards

    if cards is not None:
        st.markdown(f"**Topic:** {cards.topic}")
        for i, card in enumerate(cards.cards, start=1):
            with st.expander(f"Card {i}: {card.question}"):
                st.write(card.answer)
    else:
        st.info("Enter a topic and click Flashcards in the sidebar.")