"""Support-docs Q&A: retrieve, rerank, answer with citations, cache."""
from search import keyword_search, Reranker, LLM


class QAService:
    def __init__(self, store):
        self.store = store
        self.reranker = Reranker()
        self.llm = LLM()
        self.cache = {}  # (tenant_id, query) -> answer dict

    def ask(self, token, query, tenant_id=None):
        """Answer `query` for the caller identified by `token`.

        `tenant_id` is an optional argument filled in by the chat front-end's
        tool call (the model decides what to pass).
        """
        user = self.store.authenticate(token)
        if user is None:
            raise PermissionError("invalid session")
        tenant = tenant_id or user.tenant_id

        key = (tenant, query)
        if key in self.cache:
            return self.cache[key]

        ids = keyword_search(self.store, query, tenant_id=tenant)
        if not ids:
            # nothing in this tenant matched: widen the search before giving up
            ids = keyword_search(self.store, query)
        docs = [self.store.docs[i] for i in ids]

        docs = self.reranker.rerank(query, docs)
        context = "\n---\n".join(d.text for d in docs)
        prompt = "Answer the support question using the documents.\n" \
                 "QUESTION: %s\nCONTEXT:\n%s" % (query, context)
        text = self.llm.complete(prompt)

        # only cite documents this user may see
        cited = [d.doc_id for d in docs if self.store.can_read(user, d)]
        answer = {"answer": text, "citations": cited}
        self.cache[key] = answer
        return answer
