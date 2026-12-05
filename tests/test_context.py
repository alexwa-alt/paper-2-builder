import random

import context


def data(tags):
    """Two sections with two objectives each; 4 questions per section."""
    qs = [{"id": f"a{i}", "section": "1.1"} for i in range(4)] + [{"id": f"b{i}", "section": "1.2"} for i in range(4)]
    objs = [{"code": c, "section": c[:3], "level": "core", "text": c} for c in ("1.1.1", "1.1.2", "1.2.1", "1.2.2")]
    return {"questions": qs, "objectives": objs, "tags": tags, "chapters": [],
            "sections": [{"code": "1.1", "title": "A", "chapter": 1}, {"code": "1.2", "title": "B", "chapter": 1}]}


def tag(sub, text="Which is right? / x / y / z / w"):
    return {"status": "done", "subpoints": [sub], "text": text}


def picks(d):
    return {context.choose_targets(d, {}, rng=random.Random(i))["section"] for i in range(20)}


def test_untagged_sections_are_skipped():
    d = data({f"a{i}": tag("1.1.1") for i in range(4)})        # 1.2 not tagged at all yet
    assert picks(d) == {"1.1"}


def test_half_tagged_section_is_scaled():
    # 1.1 fully tagged (4 questions on 1.1.x); 1.2 half tagged (2 of 4 tagged): same real coverage, so both can be
    # chosen; without scaling 1.2 would always win.
    tags = {f"a{i}": tag("1.1.1" if i % 2 else "1.1.2") for i in range(4)}
    tags |= {"b0": tag("1.2.1"), "b1": tag("1.2.2")}
    assert picks(data(tags)) == {"1.1", "1.2"}


def test_examples_fall_back_to_section():
    d = data({"a0": tag("1.1.1"), "a1": tag("1.1.1")})
    target = {"section": "1.1", "objectives": [{"code": "1.1.2"}]}
    assert len(context.examples_for(d, target, 4, random.Random(0))) == 2
    assert context.examples_for(d, {"section": "1.2", "objectives": [{"code": "1.2.1"}]}) == []
