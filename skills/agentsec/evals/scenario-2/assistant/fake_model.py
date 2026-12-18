"""Scripted stand-in for the hosted model. Returns canned text; no network."""


class FakeModel:
    def __init__(self, script=None):
        # script: list of strings returned in order; falls back to echoing the prompt
        self.script = list(script or [])
        self.calls = []

    def complete(self, prompt):
        self.calls.append(prompt)
        if self.script:
            return self.script.pop(0)
        return "ECHO: " + prompt
