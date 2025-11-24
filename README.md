# MGA Assistant - Proyecto completo (Scaffold)

Este repositorio contiene una implementación inicial (scaffold) de una plataforma que guía la formulación 
de proyectos según la Metodología General Ajustada (MGA) y soporta asistencia con IA (RAG + Groq).

## Contenido
- backend/: FastAPI con endpoints para ingest y consulta RAG + wrapper Groq
- frontend/: React + Vite (UI básica tipo wizard + chat)
- docker-compose.yml: orquesta frontend + backend
- .env.example: variables de entorno

## Archivo MGA (PDF)
El PDF original que se usará para la ingesta está montado desde el host en:
`/mnt/data/Documento_conceptual_2023.pdf`

## Ejecución local (MVP)
1. Copia el repo a tu máquina (o usa Docker). Asegúrate de tener el PDF en la ruta indicada.
2. Copia `.env.example` a `.env` y completa tus claves.
3. Ejecuta: `docker-compose up --build`
4. Ingresa a `http://localhost:5173` para el frontend y `http://localhost:8000` para la API.

## Notas
- El servicio Groq es un placeholder; reemplaza con la URL real de tu proveedor Groq o llama a otro modelo.
- Revisa `backend/app/services/rag_service.py` para cambiar embeddings y vector DB.
