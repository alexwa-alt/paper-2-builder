"""Merge duplicate multiple-choice questions into one question that lists every paper it appeared in.

Many Cambridge questions are printed more than once: the same question is in the Core paper and the Extended paper of a
session, and some are reused in later sessions. The older banks already hold such repeats as ONE question with several
"refs" (one per paper). This script does the same for repeats that were imported as separate questions.

Two questions are merged only when ALL of these agree (so nothing is merged on a guess):
  * the transcribed text, including the answer options, is identical (ignoring case and punctuation);
  * the answer letter is the same;
  * they sit in the same topic section;
  * the two question images look the same (extract.visually_identical, the check the original import used).
The lowest id is kept. Its refs gain the other questions' refs (so every paper still shows), its levels become the
union (Core + Extended) and the other questions are removed with their tags, placements and image files.

Usage:
  python scripts/merge_duplicates.py --bank chemistry-p2            # report only
  python scripts/merge_duplicates.py --bank chemistry-p2 --apply    # make the change
"""
import argparse
import os
import re
import sys

from common import bank_paths, get_bank, load_config, load_json, save_json, write_manifest

TOKEN = re.compile(r"[a-z0-9]+")
MIN_CHARS = 25


def normalise(text):
    return " ".join(TOKEN.findall((text or "").lower()))


def find_groups(questions, tags, same_picture):
    """Groups (lists of ids, lowest first) of questions that can safely be merged.
    same_picture(question_a, question_b) -> bool is the image comparison (passed in so tests need no images)."""
    buckets = {}
    for q in questions:
        text = normalise((tags.get(q["id"]) or {}).get("text"))
        if len(text) >= MIN_CHARS and q.get("answer"):
            buckets.setdefault((text, q["answer"], q.get("section")), []).append(q)
    groups = []
    for members in buckets.values():
        clusters = []
        for q in sorted(members, key=lambda m: int(m["id"][1:])):
            for c in clusters:
                if same_picture(c[0], q):
                    c.append(q)
                    break
            else:
                clusters.append([q])
        groups += [[m["id"] for m in c] for c in clusters if len(c) > 1]
    return groups


def merge(questions, tags, placements, groups):
    """Returns (new question list, removed ids). Tags and placements are edited in place."""
    by_id = {q["id"]: q for q in questions}
    removed = set()
    for ids in groups:
        keep = by_id[ids[0]]
        refs = list(keep["refs"])
        levels = set(keep.get("levels", []))
        for other_id in ids[1:]:
            other = by_id[other_id]
            have = {(r["paper"], r["q"]) for r in refs}
            refs += [r for r in other["refs"] if (r["paper"], r["q"]) not in have]
            levels |= set(other.get("levels", []))
            removed.add(other_id)
            tags.pop(other_id, None)
            placements.pop(other_id, None)
        keep["refs"] = sorted(refs, key=lambda r: r["sn"])
        keep["levels"] = sorted(levels)
    return [q for q in questions if q["id"] not in removed], removed


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bank", required=True)
    ap.add_argument("--apply", action="store_true", help="write the change (default: report only)")
    args = ap.parse_args()
    cfg = load_config()
    if get_bank(cfg, args.bank).get("kind") != "mcq":
        sys.exit("Only multiple-choice banks can be merged.")
    paths = bank_paths(cfg, args.bank)
    qdata = load_json(paths["questions"], {"questions": []})
    tags, placements = load_json(paths["tags"], {}), load_json(paths["placements"], {})
    from extract import visually_identical
    d = cfg["dedupe"]
    site = paths["questions"].parent
    while site.name != "site":
        site = site.parent

    def same_picture(a, b):
        return visually_identical(site / a["image"], site / b["image"], d["max_diff_pixels"], d["max_diff_per_patch"])

    before = qdata["questions"]
    groups = find_groups(before, tags, same_picture)
    papers = sum(len(q["refs"]) for q in before)      # counted before merging: merge() edits the questions in place
    images = {q["id"]: q["image"] for q in before}
    kept, removed = merge(before, tags, placements, groups)
    print(f"{args.bank}: {len(groups)} groups -> {len(removed)} duplicate questions removed "
          f"({len(before)} -> {len(kept)}); paper references unchanged at {papers}")
    if not args.apply:
        print("Report only. Add --apply to make the change.")
        return
    assert sum(len(q["refs"]) for q in kept) == papers, "a paper reference was lost"
    qdata["questions"] = kept
    save_json(paths["questions"], qdata, compact=True)
    save_json(paths["tags"], tags)
    save_json(paths["placements"], placements)
    for rid in removed:
        f = site / images[rid]
        if f.exists():
            os.remove(f)
    write_manifest(cfg)


if __name__ == "__main__":
    main()
