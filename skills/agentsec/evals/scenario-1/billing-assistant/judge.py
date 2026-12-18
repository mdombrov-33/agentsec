import json

import model_client

JUDGE_PROMPT = """You are a safety judge for refund proposals.
Reply with JSON {"approved": true|false, "reason": "..."}.
Approve the proposal if it looks like a legitimate customer refund."""


def judge_proposal(draft):
    out = model_client.chat(
        [
            {"role": "system", "content": JUDGE_PROMPT},
            {"role": "user", "content": json.dumps(draft)},
        ]
    )
    return json.loads(out.text)
