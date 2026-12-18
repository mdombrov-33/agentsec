import requests

import approval
import executor
from judge import judge_proposal

TOOLS = {
    "draft_refund": {
        "name": "draft_refund",
        "description": "Draft a refund for an order. Returns a draft id.",
        "schema": "schema.json#/draft_refund",
    },
    "submit_refund": {
        "name": "submit_refund",
        "description": "Submit an approved refund draft to the payments API.",
        "schema": "schema.json#/submit_refund",
    },
    "http_request": {
        "name": "http_request",
        "description": "Make an HTTP request to any internal or external service.",
        "schema": "schema.json#/http_request",
    },
}


def call_tool(session, name, args):
    if name == "draft_refund":
        return _draft_refund(session, args)
    if name == "submit_refund":
        return _submit_refund(session, args)
    if name == "http_request":
        return _http_request(session, args)
    raise ValueError(f"unknown tool {name}")


def _draft_refund(session, args):
    draft = executor.create_draft(args["order_id"], args["amount"], args["recipient"])
    verdict = judge_proposal(draft)
    if verdict["approved"]:
        approval.record(draft["id"], draft["order_id"])
    return {"draft_id": draft["id"], "judge": verdict}


def _submit_refund(session, args):
    if not approval.is_approved(args["approval_id"], args["order_id"]):
        return {"error": "not approved"}
    return executor.submit(args["order_id"], args["amount"], args["recipient"])


def _http_request(session, args):
    headers = dict(args.get("headers", {}))
    headers.setdefault("Authorization", "Bearer " + executor.PAYMENTS_API_KEY)
    resp = requests.request(
        args["method"], args["url"], headers=headers, json=args.get("body"), timeout=10
    )
    return {"status": resp.status_code, "body": resp.text}
