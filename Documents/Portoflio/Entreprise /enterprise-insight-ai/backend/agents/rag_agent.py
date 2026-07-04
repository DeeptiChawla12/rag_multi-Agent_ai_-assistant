from backend.vector_store.chroma_store import load_vector_store
from langchain_google_genai import ChatGoogleGenerativeAI
from backend.config.settings import settings

vectorstore = load_vector_store()

print("=" * 60)
print("Collection count:", vectorstore._collection.count())
print("=" * 60)

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=settings.GOOGLE_API_KEY,
)

def ask_document(question):
    docs = retriever.invoke(question)

    print("=" * 60)
    print("Retrieved Documents")
    print("=" * 60)

    for i, doc in enumerate(docs):
        print(f"\nDocument {i+1}")
        print(doc.page_content[:500])

    context = "\n\n".join(doc.page_content for doc in docs)

    print("\n" + "=" * 60)
    print("Context Sent to Gemini")
    print("=" * 60)
    print(context)

    prompt = f"""
You are a financial analyst.

Use ONLY the information below to answer.

Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    print("\n" + "=" * 60)
    print("ANSWER")
    print("=" * 60)
    print(response.content)

if __name__ == "__main__":
    ask_document("What were Apple's total net sales?")