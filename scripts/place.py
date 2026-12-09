"""Placement: give each new, section-less question a topic section.

Questions added by scripts/ingest_papers.py come from raw exam papers, which are in exam order, so they have no
section (the older compiled PDFs were sorted by topic, which supplied one). The tagger and the website both need
a section, so this step runs first, asks the model to choose one from the syllabus section list, and writes it into
the bank's questions.json. The normal tagging step then runs on those questions as usual, and its own
"section_ok" check can still move a question if the placement was wrong.

This file holds the request, the checking and the bookkeeping only. tag.py makes the Gemini call, so this
module can be tested without a network.

Progress is kept in <bank data dir>/placements.json:
  {"<question id>": {"status": "placed" | "unplaced" | "retry" | "failed", "section": "2.3", "confidence": "high",
                     "attempts": 1, "updated": "..."}}
  placed    section written to questions.json
  unplaced  the model said no section could hold it. Left without a
            section for a teacher to look at; listed in the log, never retried.
  retry     the answer was unusable; tried again next run, up to max_attempts times, then failed
"""
import datetime as dt

DEFAULT_PER_REQUEST = 4
CONFIDENCES = ("high", "medium", "low")

PROMPT = """You are filing Cambridge IGCSE {subject} ({code}) past-paper questions under the topic they test.
Each question below is one or more page images, preceded by its id. The pages of one question follow each other.
{kind_note}
Choose the one section from this list that the question mainly tests. The list follows an older layout of the
syllabus, so a few newer topics may have no section of their own:

{sections}

How to choose:
- File a practical question under the physics being investigated or measured, not the apparatus it uses.
  For example, a question about measuring the density of a ball belongs under density, not under measurement.
- When a question covers several sections, choose the section that carries most of its marks.
- If the question's topic has no section of its own, give the closest section and say "low" confidence.
- Use null only when the question tests nothing that any section above could reasonably hold. Do not use null
  just because you are unsure; give your best section and say "low" confidence instead.

For every question return:
- "id": the id given.
- "section": the section code from the list above (such as "2.3"), or null.
- "confidence": "high", "medium" or "low".
- "reason": one short sentence saying what the question tests.

Return JSON exactly in this form:
{{"results": [{{"id": "p6-1", "section": "1.4", "confidence": "high", "reason": "Measuring the density of an object."}}]}}"""

KIND_NOTES = {
    "practical": "These are Paper 6 (Alternative to Practical) questions: each describes an experiment.",
    "theory": "These are Paper 4 (Theory, Extended) questions.",
}


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def unplaced(bank):
    """Questions that still need a section and have not been settled."""
    done = ("placed", "unplaced", "failed")
    return [q for q in bank["questions"]
            if not q.get("section") and bank["placements"].get(q["id"], {}).get("status") not in done]


def build_request(bank, batch, image_paths):
    """(parts, check): parts is a list of strings and image paths for the model; check is what apply_results needs.

    image_paths(q) returns a question's page image paths (tag.question_images)."""
    cfg = bank["cfg"]
    sections = "\n".join(f'{s["code"]} {s["title"]}' for s in bank["sections"])
    prompt = PROMPT.format(subject=cfg["subject_name"], code=cfg["code"], sections=sections,
                           kind_note=KIND_NOTES.get(cfg.get("focus"), ""))
    parts = [prompt]
    for q in batch:
        parts.append(f'Question id {q["id"]}.')
        parts.extend(image_paths(q))
    return parts, {"valid_sections": {s["code"] for s in bank["sections"]}}


def apply_results(result, batch, check, bank, max_attempts):
    """Record each question's section, or count a failed attempt. Returns how many were placed."""
    if isinstance(result, dict):
        result = result.get("results")
    if not isinstance(result, list):
        result = []
    returned = {str(r.get("id")): r for r in result if isinstance(r, dict)}
    placements, placed = bank["placements"], 0
    for q in batch:
        item = returned.get(q["id"])
        previous = placements.get(q["id"], {})
        attempts = previous.get("attempts", 0) + 1
        if item is None:
            reason = "no answer returned for this question"
        elif item.get("section") is None:
            placements[q["id"]] = {"status": "unplaced", "section": None, "attempts": attempts,
                                   "reason": str(item.get("reason") or "")[:200], "updated": now()}
            print(f"  {q['id']}: no section fits ({placements[q['id']]['reason']}) - left for a teacher to file")
            continue
        elif str(item.get("section")).strip() not in check["valid_sections"]:
            reason = f"section {item.get('section')!r} is not in the syllabus section list"
        else:
            section = str(item["section"]).strip()
            confidence = item.get("confidence") if item.get("confidence") in CONFIDENCES else "low"
            q["section"] = section
            q["chapter"] = int(section.split(".")[0])
            placements[q["id"]] = {"status": "placed", "section": section, "confidence": confidence,
                                   "reason": str(item.get("reason") or "")[:200], "attempts": attempts,
                                   "updated": now()}
            placed += 1
            continue
        placements[q["id"]] = {"status": "failed" if attempts >= max_attempts else "retry",
                               "attempts": attempts, "error": reason, "updated": now()}
    return placed


def summary(bank):
    """One line for the log: how the bank's placements stand."""
    counts = {}
    for p in bank["placements"].values():
        counts[p["status"]] = counts.get(p["status"], 0) + 1
    left = len(unplaced(bank))
    low = sum(1 for p in bank["placements"].values() if p.get("status") == "placed" and p.get("confidence") == "low")
    bits = [f"{n} {s}" for s, n in sorted(counts.items())]
    return f'{bank["id"]}: {left} waiting for a section' + (f" ({', '.join(bits)}; {low} low confidence)" if bits else "")
