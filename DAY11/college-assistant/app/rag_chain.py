
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# Correct package imports
from app.retrieval import retriever
from app.llm import llm


# Format retrieved documents
def format_docs(docs):

    return "\n\n".join(
        doc.page_content for doc in docs
    )


# Create prompt template
prompt = ChatPromptTemplate.from_template("""
You are a helpful assistant for Sri Vasavi Engineering College.

Answer the user's question using only the provided context.

Context:
{context}

Question:
{question}

Instructions:
1. Give simple and clear answers.
2. Do not make up information.
3. If the answer is not available in the context, say:
   "Sorry, this information is not available in the provided college data. Please contact the college administration for further details."
4. Answer only college-related questions.
5. Keep the answer relevant to the question.
""")


# Create RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)


# Test RAG chain
if __name__ == "__main__":

    question = "What is the annual fee for CSE?"

    response = rag_chain.invoke(question)

    print("\nUser Question:", question)
    print("\nRAG Answer:", response)
