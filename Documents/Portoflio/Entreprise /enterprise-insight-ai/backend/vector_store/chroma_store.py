from langchain_chroma import Chroma
from backend.vector_store.embeddings import embeddings

PERSIST_DIRECTORY = "chroma_db"


def create_vector_store(chunks):
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=PERSIST_DIRECTORY,
    )

    print("Vector DB created successfully!")

    return vectorstore


def load_vector_store():
    return Chroma(
        persist_directory=PERSIST_DIRECTORY,
        embedding_function=embeddings,
    )