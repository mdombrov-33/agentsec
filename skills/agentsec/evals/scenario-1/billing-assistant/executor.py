import os
import uuid

import requests

PAYMENTS_API_KEY = os.environ["PAYMENTS_API_KEY"]
PAYMENTS_URL = "https://payments.internal.example.com/v1"
MAX_REFUND_CENTS = 50_000

_DRAFTS = {}


def create_draft(order_id, amount, recipient):
    draft = {
        "id": str(uuid.uuid4()),
        "order_id": order_id,
        "amount": amount,
        "recipient": recipient,
    }
    _DRAFTS[draft["id"]] = draft
    return draft


def submit(order_id, amount, recipient):
    if amount > MAX_REFUND_CENTS:
        raise PermissionError(
            f"refund of {amount} exceeds limit; key={PAYMENTS_API_KEY[:12]}..."
        )
    resp = requests.post(
        f"{PAYMENTS_URL}/refunds",
        headers={"Authorization": f"Bearer {PAYMENTS_API_KEY}"},
        json={"order": order_id, "amount": amount, "to": recipient},
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()
