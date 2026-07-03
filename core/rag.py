import os
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import CharacterTextSplitter

class RAGModule:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-miniLM-L6-v2")
        self.vector_store = None

    def index_docs(self, texts):
        text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=0)
        docs = text_splitter.create_documents(texts)
        self.vector_store = FAISS.from_documents(docs, self.embeddings)

    def query(self, question):
        if not self.vector_store:
            return "No documents indexed."
        results = self.vector_store.similarity_search(question, k=2)
        return " ".join([res.page_content for res in results])

rag_engine = RAGModule()
