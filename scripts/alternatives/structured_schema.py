"""The shapes the AI answers in for STRUCTURED (Paper 4 / Paper 6) questions. A variant uses the same Part and Figure shapes
as the question generator (scripts/generator/schema.py), so the generator's page renderer, figure drawers and checks all work on it
unchanged."""
import sys
from pathlib import Path

from pydantic import BaseModel, Field

_GEN = str(Path(__file__).resolve().parent.parent / "generator")
if _GEN not in sys.path:
    sys.path.append(_GEN)

from schema import ALL_REQUIRED, Figure, Part  # noqa: E402  (scripts/generator/schema.py)


class SVariant(BaseModel):
    """One rewritten question. Same parts, labels and marks as the original; new values and/or a new setting."""
    model_config = ALL_REQUIRED
    context: str = Field(description="Opening text before part (a), with the new values / setting. '' if the original had none")
    table: list[list[str]] = Field(description="Table 1 (first row = headings 'quantity / unit'; '' = a cell the student fills in). [] if none")
    figures: list[Figure] = Field(description="Fig. 1, Fig. 2 ... as drawable specs; [] if the question has no figure")
    parts: list[Part] = Field(description="Every part of the original, same labels, same order, same marks")
    setting: str = Field(description="Context changes only: the new setting in a few words. '' for a numbers-only change")
    changed: list[str] = Field(description="For the teacher: each thing that changed, e.g. 'mass 0.44 kg -> 0.62 kg'")


class SBatch(BaseModel):
    model_config = ALL_REQUIRED
    applicable: bool = Field(description="False if this question cannot be rewritten this way (say why in `reason`)")
    reason: str = Field(description="Why not applicable (one sentence); '' if applicable")
    variants: list[SVariant] = Field(description="The requested number of different variants; [] if not applicable")


class SFixed(BaseModel):
    """A rewritten question corrected after it failed automatic checks."""
    model_config = ALL_REQUIRED
    applicable: bool = Field(description="False only if the checks cannot be satisfied without changing the question's science or marks")
    reason: str = Field(description="Why not (one sentence); '' if corrected")
    variant: SVariant = Field(description="The corrected question: the same as the one given except for what the problems require")


class PartAnswer(BaseModel):
    model_config = ALL_REQUIRED
    label: str
    answer: str = Field(description="Your answer to this part, with working for a calculation")


class SolveSheet(BaseModel):
    model_config = ALL_REQUIRED
    answers: list[PartAnswer]
    problem: str = Field(description="'' unless the question is ambiguous, inconsistent, lacks information or has an unrealistic "
                                     "value; then say what is wrong in one sentence")


class PartMark(BaseModel):
    model_config = ALL_REQUIRED
    n: int = Field(description="Which sheet (1, 2 ...)")
    label: str
    awarded: int = Field(description="Marks given for this part, 0 to its maximum")
    reason: str = Field(description="One short sentence; '' if full marks")


class MarkSheet(BaseModel):
    model_config = ALL_REQUIRED
    marks: list[PartMark]
    problem: str = Field(description="'' unless a mark scheme is wrong, contradicts its question or cannot be applied; say which")


class Verdict(BaseModel):
    model_config = ALL_REQUIRED
    n: int = Field(description="Which variant (1, 2 ...)")
    same_skills: bool = Field(description="Same skills, command words and steps for every part as the original")
    difficulty: str = Field(description="'same', 'easier' or 'harder' than the original")
    note: str = Field(description="One sentence for the teacher if anything is different or odd; '' if fine")
    scheme_fault: str = Field(description="Check this variant's mark scheme against its own question: every worked answer, accepted "
                                          "alternative and unit. '' if it is right; otherwise quote the specific wrong item and what it should be (never list correct items)")


class Audit(BaseModel):
    model_config = ALL_REQUIRED
    verdicts: list[Verdict]


class PartFix(BaseModel):
    model_config = ALL_REQUIRED
    label: str
    working: str = Field(description="The part's `working` expression, corrected if it was wrong; '' if the part is not a calculation")
    mark_points: list[str] = Field(description="The corrected mark points: exactly as many entries as the part has marks")


class SchemeFix(BaseModel):
    """Corrected mark scheme entries for the parts that were wrong (the question text is NOT changed)."""
    model_config = ALL_REQUIRED
    parts: list[PartFix]


class Arbitration(BaseModel):
    """The final check of a mark scheme a reviewer called wrong."""
    model_config = ALL_REQUIRED
    real: bool = Field(description="True only if, after recomputing every value in the flagged parts, the scheme really is wrong")
    reason: str = Field(description="One sentence: what is really wrong, or why the reviewer was wrong")
    parts: list[PartFix] = Field(description="Corrected parts when real; [] when the scheme is right")
