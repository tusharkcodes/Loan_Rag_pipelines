from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import RetrievalQA
from dotenv import load_dotenv

load_dotenv()

# 1. Load embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 2. Load Local FAISS DB
vectordb = FAISS.load_local(
    "bom_faiss_db",
    embedding_model,
    allow_dangerous_deserialization=True
)

# 3. Create retriever
retriever = vectordb.as_retriever(search_kwargs={"k": 3})

# 4. Prompt template
template = """
You are an AI assistant for personal bank loans. You MUST answer the question using ONLY the provided context.

If the answer is not in the context, respond:
"I could not find this information in the bank documents."

----------------
CONTEXT:
{context}
----------------

QUESTION:
{question}

ANSWER:
"""

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template=template
)

# 5. Load LLM
llm = ChatGoogleGenerativeAI(
  model='gemini-2.5-flash'
)

# 6. Create RetrievalQA chain (RAG)
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    chain_type="stuff",
    chain_type_kwargs={"prompt": prompt}
)

# 7. Interactive loop for multiple questions
print("Ask your questions about Bank of Maharashtra loans. Type 'exit' to quit.\n")

while True:
    question = input("Your question: ").strip()
    if question.lower() in ["exit", "quit"]:
        print("Exiting. Goodbye!")
        break

    response = qa_chain.invoke({"query": question})
    print("\n=== ANSWER ===")
    print(response["result"])
    print("\n" + "-"*50 + "\n")
