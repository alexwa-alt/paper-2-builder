"""The shapes the AI must answer in (structured output). Field descriptions are sent with every request, so they are
kept short: every word here costs tokens on every call."""
from typing import Literal

from pydantic import BaseModel, Field


class GenMCQ(BaseModel):
    """One IGCSE Paper 2 multiple-choice question."""
    stem: str = Field(description="The question, ending with '?' or ':'")
    table: list[list[str]] = Field(default_factory=list,
                                   description="Optional data table: rows of cells, first row = headings. [] if none")
    options: list[str] = Field(description="Exactly 4 options in order A-D, without letters")
    answer: Literal["A", "B", "C", "D"]
    subpoints: list[str] = Field(description="Syllabus codes this question assesses, from the list given")
    level: Literal["core", "extended"] = Field(description="extended if it needs Supplement content")
    difficulty: int = Field(description="1 easier, 2 standard, 3 harder")
    working: str = Field(description="Calculation questions only: one arithmetic expression for the correct value "
                                     "in the options' unit, e.g. 0.5*2.0*3.0**2. Otherwise ''")
    explanation: str = Field(description="For students, under 60 words: why the answer is right and why each "
                                         "other option is wrong. Quote options by their words, never by letter")


class GenBatch(BaseModel):
    questions: list[GenMCQ]


class Verdict(BaseModel):
    n: int = Field(description="Question number as given")
    ok: bool = Field(description="True if fit to give students (no major problems)")
    problems: list[str] = Field(default_factory=list, description="Major problems only; [] if ok")


class BatchReview(BaseModel):
    verdicts: list[Verdict]
