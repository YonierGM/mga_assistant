    #!/bin/bash
    # Script para ejecutar la ingesta del PDF (local dentro del contenedor)
    python - <<'PY'
from app.utils.pdf_ingest import extract_text_from_pdf, chunk_text
from app.services.rag_service import rag_service
from app.config import settings
text = extract_text_from_pdf(settings.MGA_PDF_PATH)
chunks = chunk_text(text)
print('Chunks:', len(chunks))
rag_service.ingest_pdf(chunks)
print('Ingest done')
PY
