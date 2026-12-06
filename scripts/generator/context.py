"""What to write about, and the small amount of context the writer is given.

Token saving: the writer gets only the target objectives (not the syllabus) and a few existing questions as short
text summaries (tags.json "text"), never images or PDFs."""
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import bank_paths, get_bank, load_json  # noqa: E402

MAX_TARGETS = 6           # objectives offered to one batch (the writer spreads its questions across them)
EXAMPLE_CHARS = 450       # each example question is cut to this length


class NoData(SystemExit):
    pass


def load_bank_data(cfg, bank_id):
    """questions.json, tags.json and the subject's syllabus objectives for a bank."""
    bank = get_bank(cfg, bank_id)
    allowed = ((cfg.get("generator") or {}).get("structured") or {}).get("banks") or []
    if bank["kind"] != "mcq" and bank_id not in allowed:
        raise NoData(f"AI can't write {bank_id} questions yet (generator: structured: banks in config.yaml).")
    paths = bank_paths(cfg, bank_id)
    qdata = load_json(paths["questions"])
    syllabus = load_json(paths["syllabus"])
    if not qdata or not (qdata.get("questions") or bank.get("ai_only")):
        raise NoData(f"{bank_id} has no questions yet: extract its past papers first.")
    if not syllabus or not syllabus.get("objectives"):
        raise NoData(f"{bank_id} has no syllabus.json yet: run the tagging workflow first.")
    data = {"bank": bank, "questions": qdata["questions"], "sections": qdata.get("sections") or [],
            "chapters": qdata.get("chapters") or [], "tags": load_json(paths["tags"], {}) or {},
            "objectives": syllabus["objectives"]}
    if bank.get("own_sections"):
        data = in_syllabus_sections(data, syllabus)
    return data


def section_of(subpoints):
    """The syllabus section (e.g. "5.1") most of a question's objective codes (e.g. "5.1.3") belong to."""
    secs = Counter(".".join(str(c).split(".")[:2]) for c in subpoints or [])
    return secs.most_common(1)[0][0] if secs else None


def in_syllabus_sections(data, syllabus):
    """For a bank whose past papers number their topics their own way ("own_sections: true" in config.yaml, e.g.
    Biology Paper 4 files questions under "19" and Paper 6 under "1.1 Diffusion" where the syllabus has 19.1 and
    3.1): the same data with the syllabus's sections, each past question in the syllabus section its tags point
    to. AI questions are written by syllabus section, and "section_map" turns that back into the bank's own section
    when a teacher releases one (bank_section)."""
    tags = data["tags"]
    sections = [{"code": s["code"], "title": s["title"], "chapter": int(s["code"].split(".")[0])}
                for s in (syllabus.get("outline") or {}).get("sections") or []]
    if not sections:
        sections = [{"code": c, "title": "", "chapter": int(c.split(".")[0])}
                    for c in dict.fromkeys(o["section"] for o in data["objectives"])]
    questions, votes = [], {}
    for q in data["questions"]:
        t = tags.get(q["id"]) or {}
        sec = section_of(t.get("subpoints")) if t.get("status") == "done" else None
        questions.append(dict(q, section=sec, bank_section=q.get("section"), bank_chapter=q.get("chapter")))
        if sec and q.get("section"):
            votes.setdefault(sec, Counter())[(q["section"], q.get("chapter"))] += 1
    own = data["sections"]

    def by_title(title):
        t = (title or "").strip().lower()
        return next(((s["code"], s.get("chapter")) for s in own
                     if t and (s["title"].strip().lower() == t or t in s["title"].lower())), None)

    chapter_titles = {c["num"]: c["title"] for c in (syllabus.get("outline") or {}).get("chapters") or []}
    section_map = {}
    for s in sections:
        chapter_votes = sum((v for k, v in votes.items() if k.split(".")[0] == str(s["chapter"])), Counter())
        found = (votes[s["code"]].most_common(1)[0][0] if s["code"] in votes else None) or by_title(s["title"]) \
            or (chapter_votes.most_common(1)[0][0] if chapter_votes else None) \
            or by_title(chapter_titles.get(s["chapter"]))
        if found:
            section_map[s["code"]] = {"section": found[0], "chapter": found[1]}
    # Topics the past papers never examine: file them with the nearest syllabus section that has a home here.
    codes = [s["code"] for s in sections]
    for i, c in enumerate(codes):
        if c not in section_map:
            near = [d for d in codes[i + 1:] + codes[:i][::-1] if d in section_map]
            if near:
                section_map[c] = section_map[near[0]]
    return dict(data, questions=questions, sections=sections, bank_sections=own, section_map=section_map)


def bank_section(cfg, bank_id, section, chapter):
    """The (section, chapter) a released AI question is filed under on the site: the bank's own numbering for an
    "own_sections" bank, else unchanged."""
    if not get_bank(cfg, bank_id).get("own_sections"):
        return section, chapter
    found = load_bank_data(cfg, bank_id)["section_map"].get(section)
    return (found["section"], found["chapter"]) if found else (section, chapter)


def coverage(data, extra=()):
    """How many questions (past-paper and generated) assess each objective."""
    n = Counter()
    for t in data["tags"].values():
        if t.get("status") == "done":
            n.update(t.get("subpoints") or [])
    for q in extra:
        n.update(q.get("subpoints") or [])
    return n


def objectives_for(data, level):
    objs = data["objectives"]
    if level == "core":
        objs = [o for o in objs if o.get("level") == "core"]
    return objs


def choose_targets(data, request, extra=(), rng=None):
    """The section and objectives for one batch.

    request: {"section": "1.5" (optional), "subpoints": [...] (optional), "level": "core"|"extended"|"" }.
    Without a choice, the section whose objectives have the fewest questions per objective is chosen."""
    rng = rng or random.Random()
    level = request.get("level") or ""
    objs = objectives_for(data, level)
    by_code = {o["code"]: o for o in data["objectives"]}
    counts = coverage(data, extra)

    wanted = [c.strip() for c in request.get("subpoints") or [] if c.strip()]
    if wanted:
        bad = [c for c in wanted if c not in by_code]
        if bad:
            raise NoData(f"Unknown learning objective(s): {', '.join(bad)}")
        targets = [by_code[c] for c in wanted]
        section = targets[0]["section"]
    else:
        section = (request.get("section") or "").strip()
        known = {s["code"] for s in data["sections"]}
        if section and section not in known and not any(o["section"] == section for o in objs):
            raise NoData(f"Unknown section {section!r}")
        bank = data.get("bank", {})
        if not section and bank.get("kind", "mcq") != "mcq" and (data["questions"] or bank.get("ai_sections")):
            # Practical (structured) papers examine some sections far more than others: follow the past papers'
            # spread (or, with no past papers, the bank's "ai_sections" weights from config.yaml), choosing the
            # section that AI questions have covered least compared with it.
            if data["questions"]:
                past = Counter(q.get("section") for q in data["questions"] if q.get("section") in known)
            else:
                past = Counter({str(s): w for s, w in bank["ai_sections"].items() if str(s) in known})
            made = Counter(sec_of(q) for q in extra)
            n = sum(made[s] for s in past) + 1
            total = sum(past.values())
            sections = [s for s in past if any(o["section"] == s for o in objs)]
            if sections:
                rng.shuffle(sections)
                section = max(sections, key=lambda s: n * past[s] / total - made[s])
        if not section:
            # Tagging can be unfinished (it runs hourly): scale each section's counts by how much of it is tagged,
            # and leave out sections with nothing tagged yet, so they don't look like they have never been examined.
            total, done = Counter(), Counter()
            for q in data["questions"]:
                total[q.get("section")] += 1
                if (data["tags"].get(q["id"]) or {}).get("status") == "done":
                    done[q.get("section")] += 1
            tagged = {s for s in known if done[s]}
            per = {}
            for o in objs:
                s = o["section"]
                if s in known and (s in tagged or not tagged):
                    scale = total[s] / done[s] if done[s] else 1
                    per.setdefault(s, []).append(counts[o["code"]] * scale)
            if not per:
                raise NoData("No syllabus objectives match this bank's sections.")
            low = min(sum(v) / len(v) for v in per.values())
            section = rng.choice(sorted(s for s, v in per.items() if sum(v) / len(v) <= low + 1))
        targets = [o for o in objs if o["section"] == section]
        if not targets:
            raise NoData(f"No {'Core ' if level == 'core' else ''}objectives in section {section}")
        rng.shuffle(targets)
        targets.sort(key=lambda o: counts[o["code"]])        # least covered first (stable: ties stay shuffled)
        targets = sorted(targets[:MAX_TARGETS], key=lambda o: [int(x) for x in re.findall(r"\d+", o["code"])])
    sec = next((s for s in data["sections"] if s["code"] == section), None)
    return {"section": section, "section_title": sec["title"] if sec else "",
            "chapter": sec["chapter"] if sec else int(section.split(".")[0]),
            "objectives": targets, "level": level}


def sec_of(q):
    """A draft's or released AI question's syllabus section (released ones in an own_sections bank keep it apart)."""
    return q.get("syllabus_section") or q.get("section")


def focus_skills(data, extra, allowed, k=2, rng=None, field="skills"):
    """The k practical skills (or, with field="types", Paper 4 question types) AI questions have covered least,
    compared with how often past papers use them. Drafts keep either in "skills"; released tags use field."""
    rng = rng or random.Random()
    past = Counter(s for t in data["tags"].values() if t.get("status") == "done" for s in t.get(field) or [])
    made = Counter(s for q in extra for s in (q.get("skills") or (q.get("tag") or {}).get(field) or []))
    skills = [s for s in allowed if past[s] or not past]
    total = sum(past[s] for s in skills) or 1
    n = len(extra) + 1
    rng.shuffle(skills)
    skills.sort(key=lambda s: made[s] - n * (past[s] or 1) / total)
    return skills[:k]


def shorten(text, n=EXAMPLE_CHARS):
    text = re.sub(r"\s*\n\s*", " / ", str(text or "").strip())
    return text if len(text) <= n else text[: n - 1].rsplit(" ", 1)[0] + "…"


def examples_for(data, target, n=4, rng=None, approved=()):
    """A few past-paper questions on the target objectives, as short text (style guide and 'don't copy these').

    approved: AI-written questions teachers released (generated.json). A bank with no past papers (ai_only)
    uses these instead, and any bank uses them when no past-paper question fits."""
    rng = rng or random.Random()
    codes = {o["code"] for o in target["objectives"]}
    pool = [t for t in data["tags"].values()
            if t.get("status") == "done" and t.get("text") and codes & set(t.get("subpoints") or [])
            and not t.get("repeat_of")]
    if not pool:
        live = [q["tag"] for q in approved if q.get("status") == "live" and (q.get("tag") or {}).get("text")]
        pool = [t for t in live if codes & set(t.get("subpoints") or [])]
        if not pool:
            pool = [q["tag"] for q in approved if q.get("status") == "live" and (q.get("tag") or {}).get("text")
                    and sec_of(q) == target["section"]]
    # Prefer questions that print their data as text (diagram-only questions make poor examples here).
    if not pool:      # nothing tagged with these objectives yet: use other questions from the same section
        ids = {q["id"] for q in data["questions"] if q.get("section") == target["section"]}
        pool = [t for qid, t in data["tags"].items()
                if qid in ids and t.get("status") == "done" and t.get("text") and not t.get("repeat_of")]
    pool.sort(key=lambda t: ("[" in t["text"], rng.random()))
    if data.get("bank", {}).get("kind", "mcq") != "mcq":       # structured: say how big it is and which skills it uses
        return [f"({t.get('marks') or '?'} marks; {', '.join(t.get('skills') or t.get('types') or [])}) "
                + shorten(t["text"]) for t in pool[:n]]
    return [shorten(t["text"]) for t in pool[:n]]


def section_texts(data, section, extra=()):
    """Every existing question text in a section (for the free near-duplicate check)."""
    ids = {q["id"] for q in data["questions"] if q.get("section") == section}
    texts = [t["text"] for qid, t in data["tags"].items() if qid in ids and t.get("text")]
    return texts + [text_of(q) for q in extra]


def text_of(q):
    """Any draft or released question as one string: an MCQ draft's stem and options, a structured draft's context
    and parts, or a released question's tag text."""
    if "parts" in q:
        return structured_text(q)
    if "stem" in q:
        return q["stem"] + " " + " ".join(q.get("options") or [])
    return (q.get("tag") or {}).get("text") or ""


def structured_text(q):
    """A structured draft as one string (context and part texts) for the near-duplicate check."""
    return " ".join([q.get("context", "")] + [p.get("text", "") for p in q.get("parts") or []])
