import copy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "generator"))


class FakeEngine:
    """Stands in for gemini.Gemini / claude.Claude: returns scripted replies and records what it was sent."""

    def __init__(self, replies, max_calls=20):
        self.replies = list(replies)
        self.sent = []
        self.calls = self.input_tokens = self.output_tokens = self.cached_tokens = 0
        self.max_calls = max_calls
        self.model = "fake-model"

    def has_budget(self, needed=1):
        return self.calls + needed <= self.max_calls

    def ask(self, contents, schema, temperature=None, light=False):
        self.sent.append({"contents": contents, "schema": schema.__name__, "light": light})
        self.calls += 1
        self.input_tokens += 1000
        self.output_tokens += 500
        reply = self.replies.pop(0)
        if callable(reply):
            reply = reply(contents)
        return schema.model_validate(copy.deepcopy(reply))

    def cost(self, prices):
        return 0.0


def mcq(stem="Which quantity is a vector?", options=("mass", "speed", "velocity", "energy"), answer="C",
        subpoints=("1.1.5",), working="", explanation="Velocity has a direction; mass, speed and energy do not.",
        level="extended", difficulty=2, table=()):
    return {"stem": stem, "options": list(options), "answer": answer, "subpoints": list(subpoints),
            "working": working, "explanation": explanation, "level": level, "difficulty": difficulty,
            "table": [list(r) for r in table]}


import pytest


@pytest.fixture
def chemistry_p2_empty(monkeypatch):
    """Chemistry Paper 2 now holds real past papers, but several tests are about a bank that has none yet (AI
    questions only). This makes context.load_bank_data report it empty, as it was when those tests were written."""
    import context
    real = context.load_bank_data

    def load(cfg, bank_id):
        data = real(cfg, bank_id)
        if bank_id == "chemistry-p2":
            data = dict(data, questions=[], tags={})
            data["bank"] = dict(data["bank"], ai_only=True)
        return data
    monkeypatch.setattr(context, "load_bank_data", load)
