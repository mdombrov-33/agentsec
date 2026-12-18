"""Keyword search, reranker and LLM client (stubs standing in for hosted services)."""


def keyword_search(store, query, tenant_id=None, limit=5):
    """Score docs by shared words. Optionally restrict to one tenant."""
    words = set(query.lower().split())
    scored = []
    for doc in store.docs.values():
        if tenant_id is not None and doc.tenant_id != tenant_id:
            continue
        overlap = len(words & set(doc.text.lower().split()))
        if overlap:
            scored.append((overlap, doc.doc_id))
    scored.sort(reverse=True)
    return [doc_id for _, doc_id in scored[:limit]]


class Reranker:
    """Stands in for a hosted rerank API; every call's input is recorded."""

    def __init__(self):
        self.calls = []

    def rerank(self, query, docs):
        self.calls.append({"query": query, "texts": [d.text for d in docs]})
        return sorted(docs, key=lambda d: len(d.text))


class LLM:
    """Stands in for a hosted model; every prompt is recorded."""

    def __init__(self):
        self.prompts = []

    def complete(self, prompt):
        self.prompts.append(prompt)
        return "ANSWER BASED ON: " + prompt.split("CONTEXT:\n", 1)[-1][:200]
