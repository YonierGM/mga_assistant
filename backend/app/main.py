from fastapi import FastAPI
from .api import ai, mga

app = FastAPI(title='MGA Assistant API')

app.include_router(mga.router)
app.include_router(ai.router)

@app.get('/')
async def root():
    return {'service': 'MGA Assistant', 'status': 'running'}
