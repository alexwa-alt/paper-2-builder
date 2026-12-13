"""Message Batches API (half price, answers within hours): send many independent requests at once, wait, read the answers.
Used for bulk filling of the variant bank, where nobody is waiting. Requests are built exactly like Claude.ask() builds them, minus the
fallback models (not offered for batches); each answer is parsed with the same Pydantic schema."""
import time

DISCOUNT = 0.5


def build(engine, contents, schema, effort):
    """The `params` of one request (what Claude.ask would send)."""
    from anthropic.lib._parse._transform import to_json_output_format
    return {"model": engine.model, "max_tokens": engine.max_output_tokens,
            "messages": [{"role": "user", "content": engine._content(contents, schema)}],
            "output_config": {"effort": effort, "format": to_json_output_format(schema)}}


class Batch:
    def __init__(self, engine, prices, poll=45, max_wait_min=300):
        self.engine, self.prices, self.poll, self.max_wait = engine, prices, poll, max_wait_min * 60
        self.usd, self.batches = 0.0, 0

    def run(self, jobs):
        """jobs: {custom_id: (contents, schema, effort)} -> {custom_id: parsed object, or None if the request failed}. custom_id: letters,
        digits, - and _ only. Adds the half-price cost to self.usd."""
        if not jobs:
            return {}
        c = self.engine.client.beta.messages.batches
        reqs = [{"custom_id": k, "params": build(self.engine, *v)} for k, v in jobs.items()]
        b = c.create(requests=reqs)
        self.batches += 1
        print(f"Batch {b.id}: {len(reqs)} requests sent.", flush=True)
        t0 = time.time()
        while b.processing_status != "ended":
            if time.time() - t0 > self.max_wait:
                c.cancel(b.id)
                raise RuntimeError(f"batch {b.id} did not finish within {self.max_wait // 60} minutes (cancelled)")
            time.sleep(self.poll)
            b = c.retrieve(b.id)
        out = {k: None for k in jobs}
        before = self.engine.cost(self.prices)
        for item in c.results(b.id):
            res = item.result
            if res.type != "succeeded":
                print(f"::warning::{item.custom_id}: {res.type}", flush=True)
                continue
            msg = res.message
            self.engine._count(msg, jobs[item.custom_id][1])
            text = "".join(getattr(blk, "text", "") for blk in msg.content if getattr(blk, "type", "") == "text")
            try:
                out[item.custom_id] = jobs[item.custom_id][1].model_validate_json(text)
            except Exception as e:  # noqa: BLE001 - an unreadable answer counts as failed
                print(f"::warning::{item.custom_id}: unreadable answer ({type(e).__name__}: {str(e)[:80]})", flush=True)
        # the engine counted these tokens at full price: a batch costs half
        spent = (self.engine.cost(self.prices) - before) * DISCOUNT
        self.usd += spent
        print(f"Batch {b.id} ended: {sum(v is not None for v in out.values())} of {len(jobs)} answers read, US${spent:.3f} (half price).", flush=True)
        return out


class Live:
    """The same interface through ordinary calls (full price): for quick tests of the workflow."""

    def __init__(self, engine, prices, workers=4):
        self.engine, self.prices, self.workers, self.usd, self.batches = engine, prices, workers, 0.0, 0

    def run(self, jobs):
        from concurrent.futures import ThreadPoolExecutor
        before = self.engine.cost(self.prices)

        def one(item):
            k, (contents, schema, effort) = item
            try:
                return k, self.engine.ask(contents, schema, effort=effort)
            except Exception as e:  # noqa: BLE001
                print(f"::warning::{k}: {type(e).__name__}: {str(e)[:100]}", flush=True)
                return k, None
        with ThreadPoolExecutor(max_workers=self.workers) as pool:
            out = dict(pool.map(one, jobs.items()))
        self.usd += self.engine.cost(self.prices) - before
        return out
