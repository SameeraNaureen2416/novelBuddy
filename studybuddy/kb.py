from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from studybuddy.loaders import load_all


# Day 9: Split documents into smaller chunks
def split_docs(docs, chunk_size=1000, chunk_overlap=200):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = splitter.split_documents(docs)

    return chunks


# Day 9: Load the local Hugging Face embedding model
def get_embeddings():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings


# Day 10: Build and save the Chroma vector database
def build_index(data_path="data", persist_directory="./chroma_db"):

    embeddings = get_embeddings()

    store = Chroma(
        collection_name="studybuddy",
        embedding_function=embeddings,
        persist_directory=persist_directory
    )

    # Add documents only if the collection is empty
    if not store.get(limit=1)["ids"]:

        docs = load_all(data_path)
        chunks = split_docs(docs)

        store.add_documents(chunks)

        print(f"Knowledge base created with {len(chunks)} chunks.")

    else:

        print("Knowledge base already exists. Skipping indexing.")

    return store


# Day 10: Create a retriever for semantic search
def get_retriever(store, k=4, search_type="similarity"):

    retriever = store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )

    return retriever