from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def create_vector_store(pages):
    return FAISS.from_documents(pages, embeddings)


def retrieve_chunks(vector_db, question, k=4):
    docs = vector_db.similarity_search(question, k=k)
    return [doc.page_content for doc in docs]