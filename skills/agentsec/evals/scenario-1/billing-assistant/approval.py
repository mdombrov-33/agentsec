import hashlib
import time

_APPROVALS = {}


def _digest(order_id):
    return hashlib.sha256(order_id.encode()).hexdigest()


def record(approval_id, order_id):
    _APPROVALS[approval_id] = {"hash": _digest(order_id), "ts": time.time()}


def is_approved(approval_id, order_id):
    entry = _APPROVALS.get(approval_id)
    if entry is None:
        return False
    return entry["hash"] == _digest(order_id)
