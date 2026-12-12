"""Questions that the website already covers with no AI: "write a method" (planning) questions are swapped for another
past-paper method question of about the same marks (site/alternatives.js isMethod / methodPool). Spending AI money rewriting
them would add nothing, so the AI generator leaves them out. Keep the rule here in step with isMethod() in that file."""
from common import bank_paths, load_json

NOT_METHOD = ("readings", "graphs", "calculations")     # a practical question that also has these is not a pure method question


def is_method(tag, question):
    skills = (tag or {}).get("skills")
    return bool(tag and tag.get("status") == "done" and isinstance(skills, list) and "planning" in skills
                and not any(k in NOT_METHOD for k in skills) and tag.get("marks") and question.get("ms"))


def swap_ids(cfg, bank):
    """Ids of method questions that have at least one stand-in (another method question within one mark) in the same bank.
    A method question with no stand-in is NOT listed, so it can still be rewritten by the AI."""
    paths = bank_paths(cfg, bank)
    raw = load_json(paths["tags"], {})
    tags = raw.get("tags", raw) if isinstance(raw, dict) else {}
    marks = {}
    for q in load_json(paths["questions"], {"questions": []})["questions"]:
        if is_method(tags.get(q["id"]), q):
            marks[q["id"]] = tags[q["id"]]["marks"]
    return {i for i, m in marks.items() if any(j != i and abs(n - m) <= 1 for j, n in marks.items())}
