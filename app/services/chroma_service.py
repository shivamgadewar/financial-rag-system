import chromadb

from chromadb.config import Settings



client = chromadb.Client(
    Settings(
        persist_directory="./chroma_db"
    )
)



collection = client.get_or_create_collection(
    name="financial_documents"
)



def store_embeddings(
    chunks,
    embeddings
):

    ids = []

    for i in range(len(chunks)):
        ids.append(str(i))

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist()
    )

    return "Embeddings Stored"



def search_embeddings(
    query_embedding,
    top_k=5
):

    results = collection.query(
        query_embeddings=[
            query_embedding.tolist()
        ],
        n_results=top_k
    )

    return results




def delete_document(doc_id):

    collection.delete(
        ids=[str(doc_id)]
    )

    return "Document Deleted"


def get_document_context(doc_id):

    result = collection.get(
        ids=[str(doc_id)]
    )

    return result