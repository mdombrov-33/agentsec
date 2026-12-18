"""Sample data used by the demo and local checks."""
from store import Store, Doc, User


def build_store():
    s = Store()
    s.add_user(User("alice", "acme"), "tok-alice")
    s.add_user(User("bob", "acme"), "tok-bob")
    s.add_user(User("carol", "globex"), "tok-carol")
    s.add_doc(Doc("a1", "acme", "To reset your router hold the reset button for ten seconds"))
    s.add_doc(Doc("a2", "acme", "Acme finance escalation contacts and refund approval limits",
                  owner_acl={"alice"}))
    s.add_doc(Doc("g1", "globex", "Globex warranty claims for router hardware are handled by tier two"))
    return s


if __name__ == "__main__":
    from service import QAService
    svc = QAService(build_store())
    print(svc.ask("tok-bob", "how do I reset my router"))
