"""A small wrapper round the Claude API (anthropic package), with the same methods as gemini.Gemini, so generate.py
can write questions with either. (Adapted from IBDT-exam-builder's claude.py.)

The key is read from the environment variable CLAUDE_API_KEY (the repository secret of that name, passed in by the
workflow's "claude" job), never from a file.

Differences from Gemini that callers don't need to care about:
  - Claude has no "temperature" setting on current models; ask() accepts the argument and ignores it.
  - Prompt caching: the fixed instructions at the start of every prompt are passed as a Fixed string. When a run
    makes more than one call with them (cache_fixed), the last Fixed block is marked for caching, so later calls pay
    a small fraction of the input price for that part.
  - If Claude's safety checks decline a request, the API re-runs it on another Claude model in the same call
    (server-side fallback), so a false alarm does not lose the question.
"""
import base64
import os
import threading
import time
from pathlib import Path

from gemini import QuotaError, Upload   # one QuotaError for both, so generate.py can catch either

KEY_VAR = "CLAUDE_API_KEY"
FALLBACK_BETA = "server-side-fallback-2026-07-01"

CREDIT_MSG = ("Claude credit used up: the API key's credit balance or spending limit is spent. Add credit or "
              "raise the limit at https://platform.claude.com (Settings -> Billing / Limits), then run again")


def out_of_credit(e):
    text = str(e).lower()
    return "credit balance" in text or "spend limit" in text or "spending limit" in text or "billing" in text


class Fixed(str):
    """Prompt text that is identical in every call of a run (rules, format): cached when cache_fixed is on."""


class Claude:
    def __init__(self, model, max_output_tokens=64000, max_calls=50, effort="high", timeout_s=900,
                 fallbacks="default", revision_effort=None, cache_ttl="5m"):
        key = os.environ.get(KEY_VAR, "").strip()
        if not key:
            raise SystemExit(f"{KEY_VAR} is not set. Add your Claude API key as the repository "
                             "secret CLAUDE_API_KEY (README: 'Generating questions').")
        self.model, self.effort, self.fallbacks = model, effort, fallbacks
        self.revision_effort = revision_effort or effort   # repairs and revisions ("light" calls)
        self.cache_ttl = cache_ttl                         # "5m" or "1h": how long Anthropic keeps the specimen
        # Caching only pays when the same specimen is sent again with the same answer structure (schema): the
        # cache is keyed on everything before the specimen, and that includes the schema. Storing costs more than
        # sending (1.25 x input for 5m, 2 x for 1h), so a specimen is cached from its second use in a run, or from
        # its first when generate.py knows the run repeats one type (cache_from_first_use).
        self.cache_from_first_use = False
        self.cache_fixed = False          # set by generate.py when a run makes several calls with the same rules
        self._uses = {}
        self.max_output_tokens, self.timeout_s = max_output_tokens, timeout_s
        self.max_calls, self.calls, self.attempts = max_calls, 0, 0
        self.tokens = self.input_tokens = self.output_tokens = 0
        self.cached_tokens = self.cache_write_tokens = self.thinking_tokens = 0
        self.call_log = []
        self._lock = threading.Lock()      # the counters are updated from several threads (alternatives runs questions in parallel)
        self.key_name = KEY_VAR
        self.client = self._make_client(key)
        self._files = {}
        print(f"Writing with Claude ({self.model}, effort {self.effort}).", flush=True)

    def _make_client(self, key):
        import anthropic  # imported here so tests can run without the package
        # The SDK itself retries busy (429, 529) and server (5xx) errors and dropped connections, with backoff.
        return anthropic.Anthropic(api_key=key, timeout=self.timeout_s, max_retries=4)

    # ------------------------------------------------------------------ same interface as gemini.Gemini
    def has_budget(self, needed=1):
        return self.calls + needed <= self.max_calls

    def cost(self, prices):
        """Estimated US dollars. prices: a list whose first item is {input, output, cached_input, cache_write} per
        million tokens (the list shape matches Gemini's, which has one entry per key). input_tokens includes the
        cached part; cache writes cost 1.25 x input unless cache_write is given."""
        p = (prices or [None])[0] or {"input": 0, "output": 0}
        cached_price = p.get("cached_input", p["input"])
        write_price = p.get("cache_write", p["input"] * 1.25)
        plain = self.input_tokens - self.cached_tokens - self.cache_write_tokens
        return (plain * p["input"] + self.cached_tokens * cached_price + self.cache_write_tokens * write_price
                + self.output_tokens * p["output"]) / 1e6

    def upload(self, path, mime="application/pdf"):
        """A PDF or image to attach to requests. It is read now, so a missing file shows up early."""
        item = Upload(path, mime)
        self._block(item)
        return item

    def _block(self, item):
        """The content block for a string or an Upload."""
        if not isinstance(item, Upload):
            return {"type": "text", "text": str(item)}
        if item.path not in self._files:
            if item.mime == "text/plain":       # the specimen as text (specimen_as_text): much fewer tokens
                self._files[item.path] = {"type": "document", "source": {
                    "type": "text", "media_type": "text/plain", "data": Path(item.path).read_text(encoding="utf-8")}}
            else:
                data = base64.standard_b64encode(Path(item.path).read_bytes()).decode("ascii")
                kind = "document" if item.mime == "application/pdf" else "image"
                self._files[item.path] = {"type": kind, "source": {"type": "base64", "media_type": item.mime,
                                                                     "data": data}}
        return dict(self._files[item.path])

    def _content(self, contents, schema=None):
        blocks = [self._block(c) for c in contents]
        fixed = [i for i, c in enumerate(contents) if isinstance(c, Fixed)]
        if fixed and self.cache_fixed:
            blocks[fixed[-1]]["cache_control"] = {"type": "ephemeral", **({"ttl": self.cache_ttl}
                                                                         if self.cache_ttl else {})}
            return blocks
        files = [i for i, c in enumerate(contents) if isinstance(c, Upload)]
        if files:
            key = (contents[files[-1]].path, getattr(schema, "__name__", ""))
            used = self._uses.get(key, 0)
            self._uses[key] = used + 1
            if not used and not self.cache_from_first_use:
                return blocks          # first use, and no sign it will be reused: caching would only cost more
        if files:   # cache everything up to and including the last file (the specimen pages / photo)
            blocks[files[-1]]["cache_control"] = {"type": "ephemeral", **({"ttl": self.cache_ttl}
                                                                         if self.cache_ttl else {})}
        return blocks

    def ask(self, contents, schema, temperature=None, light=False, effort=None):  # noqa: ARG002 - temperature: Gemini only
        """contents: list of strings and uploads. Returns an instance of the Pydantic schema.
        light: a repair or revision, run at revision_effort (cheaper). effort: run this one call at that effort."""
        import anthropic
        if self.calls >= self.max_calls:
            raise QuotaError(f"reached this run's limit of {self.max_calls} Claude calls")
        if self.attempts >= 4 * self.max_calls:
            raise QuotaError(f"made {self.attempts} Claude requests without enough answers; stopping")
        request = {"model": self.model, "max_tokens": self.max_output_tokens,
                   "messages": [{"role": "user", "content": self._content(contents, schema)}],
                   "output_config": {"effort": effort or (self.revision_effort if light else self.effort)},
                   "output_format": schema}
        if self.fallbacks:
            request.update(betas=[FALLBACK_BETA], fallbacks=self.fallbacks)
        for attempt in range(1, 4):
            with self._lock:
                self.attempts += 1
            try:
                # Streamed, because replies with thinking can take several minutes.
                with self.client.beta.messages.stream(**request) as stream:
                    r = stream.get_final_message()
                with self._lock:
                    self.calls += 1
            except anthropic.NotFoundError as e:
                raise SystemExit(f"Claude model {self.model!r} was not found. Change 'model:' under 'generator: claude:' in "
                                 "config.yaml.") from e
            except anthropic.AuthenticationError as e:
                raise SystemExit(f"{KEY_VAR} was refused by Claude: check the secret.") from e
            except (anthropic.BadRequestError, anthropic.PermissionDeniedError) as e:
                if out_of_credit(e):
                    raise QuotaError(CREDIT_MSG) from e
                raise
            except (anthropic.RateLimitError, anthropic.InternalServerError, anthropic.APIConnectionError) as e:
                # Still failing after the SDK's own retries: wait longer and try again.
                if attempt >= 3:
                    raise RuntimeError(f"Claude did not answer after {attempt} tries ({type(e).__name__})") from e
                print(f"::warning::Claude did not answer ({type(e).__name__}); retrying.", flush=True)
                time.sleep(30 * attempt)
                continue
            self._count(r, schema)
            if r.stop_reason == "refusal":
                raise RuntimeError("Claude declined the request (safety check), on every fallback model")
            parsed = getattr(r, "parsed_output", None)
            if parsed is not None:
                return parsed
            if r.stop_reason == "max_tokens":
                print("::warning::Claude's reply was cut off (max_output_tokens); retrying.", flush=True)
            # otherwise an unreadable reply: try again
        raise RuntimeError("Claude did not return a usable reply")

    def _count(self, r, schema):
        with self._lock:
            self._count_locked(r, schema)

    def _count_locked(self, r, schema):
        u = r.usage
        fresh = getattr(u, "input_tokens", 0) or 0
        cached = getattr(u, "cache_read_input_tokens", 0) or 0
        written = getattr(u, "cache_creation_input_tokens", 0) or 0
        out = getattr(u, "output_tokens", 0) or 0          # includes thinking
        used_in = fresh + cached + written
        self.input_tokens += used_in
        self.output_tokens += out
        self.cached_tokens += cached
        self.cache_write_tokens += written
        self.tokens += used_in + out
        self.call_log.append({"model": getattr(r, "model", self.model), "schema": getattr(schema, "__name__", ""),
                              "input": used_in, "cached": cached, "cache_write": written, "output": out})
