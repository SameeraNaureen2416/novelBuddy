from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import build_index, get_retriever


# Load the existing Chroma vector database
store = build_index()

# Create a retriever
retriever = get_retriever(store, k=4)


# Prompt for answering questions using retrieved notes
rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are StudyBuddy, a helpful study assistant.

Answer the user's question using ONLY the provided context.

Rules:
1. Do not use outside knowledge.
2. If the context does not contain the answer, say:
   "I don't know from these notes."
3. Give a clear and simple explanation.
4. Do not invent facts or sources.
5. At the end, mention the source file and page
   using the source information provided in the context.

Context:
{context}"""
    ),
    ("human", "{question}")
])


# Format retrieved documents with their source information
def format_docs(docs):

    if not docs:
        return "No relevant information was retrieved."

    return "\n\n".join(
        f"[Source: {doc.metadata.get('source', 'Unknown')}, "
        f"Page: {doc.metadata.get('page', 'Not available')}]\n"
        f"{doc.page_content}"
        for doc in docs
    )


# Build the RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)