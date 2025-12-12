from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from data_scrapping import fetchLoanData

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150,
    length_function=len,
)

docs = fetchLoanData()

chunks = text_splitter.split_documents(docs)
print("Total chunks:", len(chunks))

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


vectordb = FAISS.from_documents(
    documents=chunks,
    embedding=embedding_model
)

vectordb.save_local("bom_faiss_db")



