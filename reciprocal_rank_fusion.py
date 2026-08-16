def reciprocal_rank_fusion(rankings, k=60, top_k=10):
    scores = {}
    doc_lookup = {}

    for ranking in rankings:
        for rank, doc in enumerate(ranking):
            doc_id = doc.metadata["_id"]

            # store document reference
            doc_lookup[doc_id] = doc

            # compute score
            scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank + 1)

    # sort by score
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    # return top documents
    return [doc_lookup[doc_id] for doc_id, _ in ranked[:top_k]]
