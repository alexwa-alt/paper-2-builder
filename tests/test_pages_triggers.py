"""Every workflow that saves results into site/ must be listed in the Publish site workflow's `workflow_run` triggers
(.github/workflows/pages.yml). A commit made with a workflow's own token never triggers the publish by itself, so a workflow
missing from the list leaves its result unpublished until something else publishes (found with "8. Build or check a paper
with AI": its results waited minutes to an hour; "9. Make alternatives", which was listed, waited 2 seconds)."""
import re
from pathlib import Path

import yaml

WORKFLOWS = Path(__file__).resolve().parents[1] / ".github" / "workflows"
NOT_PUBLISHING = {"pages.yml", "tests.yml"}
# Saves results that the website reads through GitHub's API (vault.js apiBytes), so it needs no publish of its own.
READ_VIA_API = {"build-paper.yml"}


def _name(path):
    return yaml.safe_load(path.read_text())["name"]


def test_every_workflow_that_saves_results_triggers_a_publish():
    pages = yaml.safe_load((WORKFLOWS / "pages.yml").read_text())
    listed = set(pages[True]["workflow_run"]["workflows"])        # YAML reads the key `on` as True
    missing = []
    for path in sorted(WORKFLOWS.glob("*.yml")):
        if path.name in NOT_PUBLISHING | READ_VIA_API:
            continue
        text = path.read_text()
        if re.search(r"--push|git push|sync\.publish|git commit", text) and _name(path) not in listed:
            missing.append(f"{path.name}: {_name(path)}")
    assert not missing, "Add these to workflow_run.workflows in pages.yml:\n" + "\n".join(missing)


def test_listed_names_exist():
    pages = yaml.safe_load((WORKFLOWS / "pages.yml").read_text())
    names = {_name(p) for p in WORKFLOWS.glob("*.yml")}
    unknown = [n for n in pages[True]["workflow_run"]["workflows"] if n not in names]
    assert not unknown, f"pages.yml lists workflows that do not exist (a typo means that publish never runs): {unknown}"


def test_api_only_workflows_are_not_listed():
    """build-paper.yml's results are read by the website through GitHub's API; listing it would add a queued publish per build."""
    pages = yaml.safe_load((WORKFLOWS / "pages.yml").read_text())
    listed = set(pages[True]["workflow_run"]["workflows"])
    for name in READ_VIA_API:
        assert _name(WORKFLOWS / name) not in listed


def test_publish_leaves_out_the_staff_only_alternative_images():
    """The website reads those images from the repository (vault.js imageURL), so the publish must not carry them: they were
    335 MB of the 951 MB folder. The job must also not fail if they are absent (nothing else may need them)."""
    pages = yaml.safe_load((WORKFLOWS / "pages.yml").read_text())
    steps = pages["jobs"]["deploy"]["steps"]
    checkout = next(s for s in steps if str(s.get("uses", "")).startswith("actions/checkout"))
    assert "!/site/data/staff/alternatives/images/" in checkout["with"]["sparse-checkout"]
    assert checkout["with"]["sparse-checkout-cone-mode"] is False
    assert "/*" in checkout["with"]["sparse-checkout"].split()
