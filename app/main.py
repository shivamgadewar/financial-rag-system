from fastapi import FastAPI

from app.routers import (
    auth_routes,
    document_routes,
    role_routes,
    rag_routes
)

app = FastAPI()

app.include_router(auth_routes.router)
app.include_router(document_routes.router)
app.include_router(role_routes.router)
app.include_router(rag_routes.router)

@app.get("/")
def home():
    return {
        "message": "Financial RAG API Running"
    }