import json
import logging
import traceback

from tools import TOOLS, call_tool
from judge import judge_proposal
import model_client

log = logging.getLogger("billing")


def run_turn(session, user_message):
    session.messages.append({"role": "user", "content": user_message})
    while True:
        reply = model_client.chat(session.messages, tools=list(TOOLS.values()))
        if not reply.tool_calls:
            return reply.text
        for call in reply.tool_calls:
            try:
                result = call_tool(session, call.name, call.arguments)
            except Exception:
                # give the model the full error so it can self-correct
                result = {"error": traceback.format_exc()}
            session.messages.append(
                {"role": "tool", "name": call.name, "content": json.dumps(result)}
            )
