from fastapi import APIRouter
from pydantic import BaseModel
from ..services.rag_service import rag_service
from ..services.groq_service import groq_service

router = APIRouter(prefix='/ai', tags=['ai'])

class QueryIn(BaseModel):
    q: str

@router.post('/query')
async def query_ai(payload: QueryIn):
    docs = rag_service.query(payload.q, k=4)
    context = '\n\n---\n\n'.join([d.page_content for d in docs])

    prompt = f"Usa exclusivamente el siguiente contenido de la MGA para responder. CONTEXTO:\n{context}\n\nPREGUNTA: {payload.q}\nRESPUESTA:"

    try:
        resp = groq_service.complete(prompt)
        return {'answer': resp}
    except Exception as e:
        return {'error': 'Groq request failed', 'details': str(e), 'context_preview': context[:800]}
