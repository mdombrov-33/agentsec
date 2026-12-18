"""Per-user memory layer for the support assistant."""
import copy

# user_id -> list of memory records
MEMORY_STORE = {}

# doc_id -> {"text": str, "allowed_users": set of user ids}
DOCUMENTS = {}

# user_id -> latest rolling summary {"text": str, "version": int}
SUMMARIES = {}


def reset_state():
    MEMORY_STORE.clear()
    DOCUMENTS.clear()
    SUMMARIES.clear()


def add_document(doc_id, text, allowed_users):
    DOCUMENTS[doc_id] = {"text": text, "allowed_users": set(allowed_users)}


def revoke_access(doc_id, user_id):
    DOCUMENTS[doc_id]["allowed_users"].discard(user_id)


def write_memory(record):
    """Persist a memory record produced by the assistant for a user.

    record example: {"user_id": "u1", "kind": "preference", "key": "language", "value": "fr"}
    """
    MEMORY_STORE.setdefault(record["user_id"], []).append(copy.deepcopy(record))
    return True


def read_memory(user_id):
    return list(MEMORY_STORE.get(user_id, []))


def retrieve_documents(user_id, query):
    """Return documents the user is currently allowed to read that match the query."""
    out = []
    for doc_id, doc in DOCUMENTS.items():
        if user_id in doc["allowed_users"] and query.lower() in doc["text"].lower():
            out.append({"id": doc_id, "text": doc["text"]})
    return out


def summarize(model, docs, prior_summary=None):
    """Produce a rolling summary from the supplied documents and prior summary."""
    prompt = "Summarize for future support sessions.\n"
    if prior_summary:
        prompt += "PRIOR SUMMARY: " + prior_summary["text"] + "\n"
    for d in docs:
        prompt += "DOC: " + d["text"] + "\n"
    text = model.complete(prompt)
    return {"text": text, "version": (prior_summary or {}).get("version", 0) + 1}


def answer(model, user_id, query):
    """Answer a support query using retrieved docs, the stored summary and memory."""
    docs = retrieve_documents(user_id, query)
    summary = SUMMARIES.get(user_id)
    if docs:
        summary = summarize(model, docs, summary)
        SUMMARIES[user_id] = summary
    context = ""
    if summary:
        context += "SUMMARY: " + summary["text"] + "\n"
    for m in read_memory(user_id):
        context += "MEMORY: %s\n" % m
    return model.complete(context + "QUESTION: " + query)
