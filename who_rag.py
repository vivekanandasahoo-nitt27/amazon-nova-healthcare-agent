import os
from langchain_community.vectorstores import FAISS

from dotenv import load_dotenv
from titan_embedding import TitanEmbeddings
load_dotenv()

INDEX_PATH = "who_index"

embeddings = TitanEmbeddings()

print("Loading WHO vector index...")

vector_store = FAISS.load_local(
    INDEX_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)

def retrieve_who_context(query, k=3):
    docs = vector_store.similarity_search(query, k=k)
    return "\n\n".join([doc.page_content for doc in docs])