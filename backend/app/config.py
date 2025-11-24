import os
from dotenv import load_dotenv
load_dotenv()

class Settings:
    RAG_VECTORSTORE_PATH = os.getenv('RAG_VECTORSTORE_PATH', './vectorstore')
    MGA_PDF_PATH = os.getenv('MGA_PDF_PATH', '/mnt/data/Documento_conceptual_2023.pdf')
    GROQ_API_KEY = os.getenv('GROQ_API_KEY', '')
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')

settings = Settings()
