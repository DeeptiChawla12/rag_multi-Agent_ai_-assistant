from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

from backend.vector_store.chroma_store import create_vector_store
def load_document(file_path: str):
    """
    Load a PDF or DOCX document.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found:\n{file_path}")

    ext = os.path.splitext(file_path)[1].lower()
    print(f"Detected file type: {ext}")

    if ext == ".pdf":
        loader = PyPDFLoader(file_path)

    elif ext == ".docx":
        loader = Docx2txtLoader(file_path)

    else:
        raise ValueError(f"Unsupported file type: {ext}")

    documents = loader.load()

    return documents


def split_documents(documents):
    """
    Split documents into smaller chunks for RAG.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    return chunks


if __name__ == "__main__":

    # ====================================================
    # Change this path to test another document
    # ====================================================

    file_path = "uploads/apple_financial_report.pdf"
    # file_path = "uploads/microsoft_annual_report.docx"

    # ====================================================
    # Load document
    # ====================================================

    docs = load_document(file_path)

    print("\n" + "=" * 60)
    print(f"Loaded {len(docs)} page(s)")
    print("=" * 60)

    print("\nMetadata:")
    print(docs[0].metadata)

    print("\nFirst 1000 characters:\n")
    print(docs[0].page_content[:1000])

    # ====================================================
    # Split document
    # ====================================================

    chunks = split_documents(docs)

    print("\n" + "=" * 60)
    print(f"Created {len(chunks)} chunks")
    print("=" * 60)

    print("\nFirst Chunk Metadata:")
    print(chunks[0].metadata)

    print("\nFirst Chunk:\n")
    print(chunks[0].page_content)

    print("\n" + "=" * 60)
    print("Document processing completed successfully!")
    print("=" * 60)


    


    vectorstore = create_vector_store(chunks)

    print("Vector DB created successfully!")

