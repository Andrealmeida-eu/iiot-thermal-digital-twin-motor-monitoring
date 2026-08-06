from fastapi import FastAPI
from app.api.lifespan import lifespan
from app.api.routes import router

app = FastAPI(
    title="API de Manutenção - Vidraria", 
    description="Arquitetura Desacoplada e POO",
    lifespan=lifespan
)

# Registra as rotas HTTP
app.include_router(router)