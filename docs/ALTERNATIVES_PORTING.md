# Porting "Make alternatives" to another question-bank repository

For a Claude Code session working in `alexwa-alt/ib-physics-paper-builder` (a private copy of this repo made before the alternatives
work). Read this first, then read the code and tests it points to: they are the real specification. This repo is public, so attach it
read-only (`add_repo`, access "read") and work from it directly.

## 1. What "alternatives" is

Classes sit the same test on different days, so each past-paper question can have stored *variants*: new numbers, a new context, or
both. A variant is only stored after code checks and a blind AI solve. Teachers see variants on the site (staff only), can approve or
retire them, and a test builder offers a stored variant instead of the original.

Flow: site (browser) sends an encrypted job -> GitHub Actions decrypts it -> Claude writes variants -> checks -> encrypted bank
`site/data/staff/alternatives/<bank>.enc` (+ encrypted page images) is committed -> site decrypts and shows them.

## 2. What the IB repo already has, and what it lacks

Already there (copied from here): `scripts/generator/*` (Claude wrapper, vault, store, sync, figures, circuits, render), tagging,
the staff vault, tests for those. Missing (to be ported): everything alternatives:

| Port | From this repo |
|---|---|
| Core | `scripts/alternatives/*.py` (20 files) |
| Launchers | `scripts/alternatives_*.py` (12 files) |
| Site | `site/altai.js`, `site/alternatives.js`, `site/review.js`, plus the hooks in `site/index.html`, `site/styles.css`, `site/app.js` |
| Workflows | `alternatives.yml` (the live job), `alternatives-pilot.yml` (9a, Paper 2 MCQ pilot), `alternatives-structured-pilot.yml` (9b, structured pilot, templates, count, import, redraw) |
| Tests | `tests/test_alternatives*.py`, `test_review*.py`, `alternatives_check.mjs`, `review_check.mjs` |
| Config | the `alternatives:` block in `config.yaml` |

IB banks (from the IB README): `physics-p1a` (1A multiple choice, 4177 questions), `physics-p1b` (1B data, 67), `physics-p2`
(2 structured, 2999). The IB bank ids have no per-subject folder (`site/data/p2/`), whereas here it is `site/data/physics/p4/`; check
`common.bank_paths` in each repo.

Mapping of bank kinds: IB 1A = this repo's Paper 2 (MCQ pipeline: `generate.py`, `verify.py`, `prompts.py`, needs `mcq_text.json`).
IB P2 and 1B = this repo's Paper 4/6 (structured pipeline: `structured_*.py`, `template.py`, needs the enriched text version).

## 3. Generic vs. specific

**Generic (should port almost unchanged):**
- The checks: `verify.py` (MCQ numbers/context), `structured_verify.py` (picture round trip, table reading hints, formula-digit stripping,
  numeric-quantity checks), the safe arithmetic evaluator (`verify.evaluate`).
- The pipeline mechanics: blind solve with a control solve of the original, repair rounds, arbiter, retry caps, call caps.
- Parametric templates (`template.py`): one AI call writes a template, code makes variants. Cheapest route (about $0.013-0.02 a question).
- `batch.py` (Message Batches API, half price), `importer.py`, `cache.py`, `index.py`, `pictures.py`.
- The free steps: bank counts, import, redraw, merge.
- The review queue (`review.js`).

**IB-specific, must be adapted (do these deliberately, not by search and replace):**
1. **Marking.** Cambridge mark schemes are one mark point per mark. IB schemes use "Award [1] for..." bullets, "ECF", "OWTTE",
   alternative answers and bracketed marks. `structured_schema.Part.mark_points` ("exactly as many entries as the part has marks")
   and `structured_prompts.py` need rewriting around the IB style; the blind marking prompt and the equivalence audit too.
2. **SL/HL and themes.** Questions carry `levels` (SL/HL) and Themes A-E. Variants must keep the same level and the same syllabus
   learning objective. `sp.` skill lists and "skills differ" in `review.js` assume Cambridge skills.
3. **Question types.** IB 1B is data-analysis (uncertainties, graphs, significant figures); IB P2 Option questions (relativity,
   engineering, imaging, astrophysics) differ from Cambridge; the generator needs rules for uncertainties and sig figs, which
   `numbers_rules` never had to handle. Expect the "new numbers" rules to need work on propagated uncertainties.
4. **Subject constants.** `numbers_rules/context_rules/solve_rules(subject)` already take a subject. IB is physics only, so keep
   `Physics` and drop the chemistry/biology addenda unless IB Chemistry/Biology repos follow. The IB data booklet values (not the
   Cambridge constants) must be listed as "data-book values, never changed" (this is how Chemistry P2's pass rate went 66% to 93%).
5. **Banks list.** A bank must be in both `config.yaml` `alternatives.banks` and `site/altai.js` `AltAI.BANKS`, and structured banks
   also need `alt_index.json` (`python scripts/alternatives_index.py`; a test enforces freshness).
6. **Text versions.** Variants need a faithful text version of each original (`mcq_text.json` for MCQ, `enriched.json` for structured).
   The IB tagging pipeline produces these; check they are good before spending anything.
7. **Page layout.** `generator/render.py` draws variant pages at `PAGE_W_MM=160`, 40 pt of working space per mark
   (`WORK_PT_PER_MARK`), sized from a Cambridge page; IB pages and spacing differ.
8. **Security / legal.** The IB repo is private and the papers are IBO-copyrighted. Pilot reports here contain question text because
   this repo's questions are public; in the IB repo keep reports private, and never print question text in Actions logs.

## 4. Pass-rate lessons (each one cost real money to learn; the tests lock them in)

Whole-question rewriting (the method that works) went from about 59% to 83-97% through these, in order of impact:
1. **Code chooses new input values** (`sp.suggest_values`, different per variant): the AI otherwise picks near-identical numbers.
2. **Table interpolation hints** (`sv.data_hints`) so a "read from the table" answer is computed from the new table.
3. **Repairs at high effort** (`REPAIR_EFFORT="high"`), feeding the exact failing check back to the AI.
4. **Final arbiter** (`_arbitrate`): when the reviewer still disagrees after the repair limit, a last call at high effort decides
   "real fault" (corrected and re-checked) or "false alarm" (variant stands, recorded in its notes). Part of the later pass-rate gain is
   this leniency, so variants cleared by it deserve teacher review.
5. **Answer autofix and carry-forward** (a later part uses an earlier part's answer), the scale-reading fix, and a high-effort control
   solve using the printed pages.
6. **MCQ repair** (Paper 2): one repair call per variant that fails a code check, except duplicates. Added data-book constants to the
   "never change" list. A free pre-filter skips questions whose only numbers are inside formulas (no AI call).

Do NOT port or rely on **chain mode** (part-by-part rewriting): it was worse (P6 46% vs 71%, P4 59% vs 83%).

Measured pass rates (real AI, Sonnet 5.5, medium effort): Physics P4 83%, Chemistry P4 97%, Biology P4 100%, P6 83-93%, Chemistry P2
86%, Biology P2 73%. Templates: Physics P4 59-73%, others lower; templates suit calculation questions, not recall.

## 5. Pitfalls that already bit us

- **Importer dropped "uncertain" solves** (`GOOD_SOLVE` omitted it) so good variants were silently never stored. A store step must
  report what it skipped and why; ours does (`skipped` counts). Check them.
- **A bank not in both lists is never shown** (config and `AltAI.BANKS`); we told the user a bank was live when it was not.
- **`options: [no, live, batch]` in workflow YAML:** `no` parses as false. Quote values.
- **Workflows that pipe through `tee` hide failures** (a `ZeroDivisionError` left a "success" run with no report). Use `set -o pipefail`.
- **Concurrency:** 9a/9b share `group: data-writes`, `cancel-in-progress: false`, so only ONE run can be queued. Dispatch the next only
  after the previous has started. A run uses the branch head at the moment it starts; do not push code while a pending run must keep
  the old code.
- **Spend caps only stop NEW questions.** In-flight work overshoots (a $5 cap gave $6.61). Keep headroom.
- **Encrypted files do not merge in git.** Use `alternatives_merge_banks.py`; do not hand-resolve `.enc` conflicts.
- **Crash after paying:** an absurd exponent raised OverflowError in `generator/checks.py` after a batch was paid; `make_instances` now
  catches it. Any new numeric code path needs the same guard.
- **Pictures:** mixed/keep questions need the original picture cropped (`pictures.ensure`), or the variant says "see Fig. 2" with no
  figure. Figure round-trip tolerance: fail only if more than half the picture's values are lost.
- **Never log question text** for reserved or staff questions; reports in a public repo are for public papers only.

## 6. Cost benchmarks (US$)

Whole-question structured: about $0.11-0.15 a question (Paper 4 style), $0.26-0.31 (Paper 6 style, longer). Template (batch): $0.013-0.02.
MCQ numbers: about $0.011-0.019. Plan a pilot of 20-25 questions ($2-5) per bank before anything bigger.
The live job's limits are `max_calls` only; `max_usd_per_run` / `max_usd_per_day` are intentionally unset (the budget-holder decides).

## 7. Suggested build order (stop and check after each)

1. Copy tests first: `tests/test_alternatives*.py`, `test_review*.py`. Port the core and launchers; get the suite green with IB fixtures.
2. Make the free steps work on IB data: `alternatives_index.py` (needs `alt_index.json`), bank counts (workflow 9b `merge_from=count`).
3. Adapt marking and schema for IB (section 3, item 1) and the numbers/context rules (items 3-4). This is most of the work.
4. A $2-5 **pilot** on 20 questions of one bank (1A MCQ via workflow 9a is the cheapest start), read the report by hand, fix, repeat.
5. Only then: templates, batch, storing (`store=yes`), site files and the staff review queue, then switch banks on in both lists.
6. Leave the live job (`alternatives.yml`) and site hooks last; they need the banks and the secrets (`CLAUDE_API_KEY`, `SITE_PASSWORD`).

Standing rule from the owner: every run must store its good variants (there is no advantage to discarding them).
