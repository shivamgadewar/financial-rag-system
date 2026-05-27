from sentence_transformers import CrossEncoder

reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)

def rerank_documents(
    query,
    retrieved_docs
):

    pairs = []

    for doc in retrieved_docs:
        pairs.append([query, doc])

    scores = reranker.predict(pairs)

    ranked = sorted(
        zip(retrieved_docs, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return ranked[:5]