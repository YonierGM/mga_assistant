from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
from ..config import settings
import os

class RAGService:
    def __init__(self):
        # BGE-small en ONNX (no usa Torch)
        self.embeddings = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5",
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True}
        )

        self.vs_dir = settings.RAG_VECTORSTORE_PATH

    def ingest_pdf(self, text_chunks):
        os.makedirs(self.vs_dir, exist_ok=True)

        chroma = Chroma.from_texts(
            texts=text_chunks,
            embedding=self.embeddings,
            persist_directory=self.vs_dir,
        )

        chroma.persist()
        return True

    def query(self, query_text, k=4):
        chroma = Chroma(
            persist_directory=self.vs_dir,
            embedding_function=self.embeddings
        )

        docs = chroma.similarity_search(query_text, k=k)
        return docs

rag_service = RAGService()
