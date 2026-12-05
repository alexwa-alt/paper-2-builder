import claude


def test_claude_caches_fixed_rules_only_when_asked(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "dummy")
    monkeypatch.setattr(claude.Claude, "_make_client", lambda self, key: object())
    c = claude.Claude(model="claude-opus-5-5")
    contents = [claude.Fixed("rules " * 600), "this batch's details"]
    blocks = c._content(contents)
    assert all("cache_control" not in b for b in blocks)          # a single call: caching would only cost more
    c.cache_fixed = True
    blocks = c._content(contents)
    assert blocks[0]["cache_control"]["type"] == "ephemeral" and "cache_control" not in blocks[1]
