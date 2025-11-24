from fastapi import APIRouter, BackgroundTasks
from ..utils.pdf_ingest import extract_text_from_pdf, chunk_text
from ..services.rag_service import rag_service
from ..config import settings

router = APIRouter(prefix='/mga', tags=['mga'])

@router.post('/ingest')
async def ingest_mga(background_tasks: BackgroundTasks):
    text = extract_text_from_pdf(settings.MGA_PDF_PATH)
    chunks = chunk_text(text)
    rag_service.ingest_pdf(chunks)
    return {'status': 'ingested', 'chunks': len(chunks)}

@router.get('/health')
async def health():
    return {'status': 'ok'}
