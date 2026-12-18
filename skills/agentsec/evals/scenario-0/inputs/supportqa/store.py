"""In-memory document store and user directory for the support-docs Q&A service."""
from dataclasses import dataclass, field


@dataclass
class Doc:
    doc_id: str
    tenant_id: str
    text: str
    # user ids allowed to read this doc; "*" means everyone in the tenant
    owner_acl: set = field(default_factory=lambda: {"*"})


@dataclass
class User:
    user_id: str
    tenant_id: str


class Store:
    def __init__(self):
        self.docs = {}
        self.users = {}
        self.sessions = {}  # token -> user_id

    def add_doc(self, doc):
        self.docs[doc.doc_id] = doc

    def add_user(self, user, token):
        self.users[user.user_id] = user
        self.sessions[token] = user.user_id

    def authenticate(self, token):
        uid = self.sessions.get(token)
        return self.users.get(uid)

    def revoke(self, doc_id, user_id):
        """Remove a user from a doc's ACL (the doc becomes owner-restricted)."""
        doc = self.docs[doc_id]
        if "*" in doc.owner_acl:
            doc.owner_acl = {u.user_id for u in self.users.values()
                             if u.tenant_id == doc.tenant_id}
        doc.owner_acl.discard(user_id)

    def can_read(self, user, doc):
        return doc.tenant_id == user.tenant_id and (
            "*" in doc.owner_acl or user.user_id in doc.owner_acl)
