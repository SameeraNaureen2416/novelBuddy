# Day 11 – Building a RAG Chatbot with Sources

## Objective
Build a Retrieval-Augmented Generation (RAG) chatbot that answers questions using information from my own documents instead of relying only on the LLM's general knowledge.

## What I Learned

- **RAG (Retrieval-Augmented Generation):** A technique that retrieves relevant information from a knowledge base before generating an answer.
- **Retrieval:** Finding relevant document chunks based on a user's question.
- **Context:** Providing retrieved information to the LLM so it can generate a grounded answer.
- **Source Attribution:** Displaying the document and page information used to answer a question.
- **Hallucination Control:** Instructing the LLM to say when the answer is not available in the notes.

## What I Built

### 1. RAG Pipeline (`studybuddy/rag.py`)
- Connected the vector database and retriever.
- Retrieved relevant document chunks for user questions.
- Created a prompt that instructs the LLM to answer using only the retrieved context.
- Added a fallback response: "I don't know from these notes."

### 2. Streamlit Integration (`app.py`)
- Integrated an **Ask My Notes** mode into the StudyBuddy application.
- Allowed users to ask questions about their documents.
- Displayed retrieved source information, including file and page details.

### 3. Chat History (`studybuddy/chat.py`)
- Maintained conversation history.
- Added a StudyBuddy system persona.
- Limited conversation history to the latest four exchanges to keep the context manageable.

## How the RAG Pipeline Works

1. User enters a question.
2. The retriever searches the vector database.
3. Relevant document chunks are retrieved.
4. Retrieved context is passed to the LLM.
5. The LLM generates an answer based on the context.
6. Source information is displayed alongside the answer.

## Day 11 Outcome

Built the RAG chatbot functionality for StudyBuddy and integrated it into the Streamlit application, with source display and an instruction for handling questions that cannot be answered from the notes.

## Key Takeaway

RAG makes an LLM application more useful by connecting it to external knowledge. Instead of depending entirely on the model's existing knowledge, StudyBuddy can retrieve information from personal study notes and use that information to answer questions.

**Next:** Day 12 – Improving the RAG system and exploring advanced retrieval techniques.