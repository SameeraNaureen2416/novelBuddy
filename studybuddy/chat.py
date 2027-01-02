from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)

from studybuddy.llm import get_llm


PERSONA = """
You are StudyBuddy, a friendly AI study assistant for beginners.

Your responsibilities:
1. Explain concepts in simple and understandable language.
2. Use examples whenever possible.
3. Be patient and encouraging.
4. Do not make up facts.
5. If you are unsure about something, clearly say so.
6. Ask helpful follow-up questions when appropriate.
7. Remember relevant details from the conversation.

Keep your answers clear, beginner-friendly and useful.
"""

MAX_HISTORY = 4

llm = get_llm()


def chat(history, user_text):

    # Create conversation history if it does not exist
    if not isinstance(history, list):
        history = []

    # Add system persona at the beginning
    if not history:
        history.append(
            SystemMessage(content=PERSONA)
        )

    # Add user's message
    history.append(
        HumanMessage(content=user_text)
    )

    # Get response from LLM
    response = llm.invoke(history)

    answer = response.content

    # Add AI response to history
    history.append(
        AIMessage(content=answer)
    )

    # Keep only the latest four conversation exchanges
    if len(history) > (1 + MAX_HISTORY * 2):
        history[:] = [
            history[0]
        ] + history[-(MAX_HISTORY * 2):]

    return answer