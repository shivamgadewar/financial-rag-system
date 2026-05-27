from fastapi import APIRouter

from app.services.pdf_service import extract_text

from app.services.chunk_service import (
    create_chunks
)

from app.services.embedding_service import (
    generate_embeddings,
    model
)

from app.services.chroma_service import (
    store_embeddings,
    search_embeddings,
    
)
from app.services.chroma_service import delete_document
from app.services.chroma_service import get_document_context

from app.services.rerank_service import (
    rerank_documents
)

router = APIRouter(
    prefix="/rag",
    tags=["RAG"]
)




@router.post("/index-document")
def index_document(path: str):

    text = extract_text(path)

    chunks = create_chunks(text)

    embeddings = generate_embeddings(chunks)

    store_embeddings(
        chunks,
        embeddings
    )

    return {
        "message": "Document Indexed Successfully"
    }




@router.post("/search")
def semantic_search(query: str):

    query_embedding = model.encode(query)

    results = search_embeddings(
        query_embedding,
        top_k=20
    )

    documents = results["documents"][0]

    ranked_results = rerank_documents(
        query,
        documents
    )

    return {
        "results": ranked_results
    }



@router.get("/context/{document_id}")
def get_context(document_id: int):

    result = get_document_context(
        document_id
    )

    return result



@router.delete("/remove-document/{id}")
def remove_document_route(id: int):

    delete_document(id)

    return {
        "message": "Document Removed"
    }