"""The shapes the AI must answer in (structured output). Field descriptions are sent with every request, so they are
kept short: every word here costs tokens on every call."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


def _all_required(schema):
    """Send every field as required: Claude limits how many optional fields a reply format may have ("Schema is too
    complex"). The defaults still apply when a reply is read, so older drafts and tests stay valid."""
    props = schema.get("properties") or {}
    for p in props.values():
        p.pop("default", None)
    schema["required"] = list(props)


ALL_REQUIRED = ConfigDict(json_schema_extra=_all_required)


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


# ---------------------------------------------------------------- structured questions (Paper 6, later Paper 4)
class Figure(BaseModel):
    """A figure drawn by code from these values (never an AI picture). Fill only the fields for its kind."""
    model_config = ALL_REQUIRED
    kind: Literal["graph", "grid", "circuit", "scale"] = Field(
        description="graph: plotted data to read from; grid: blank graph paper for the student to plot on; "
                    "circuit: circuit diagram; scale: an instrument showing a reading")
    x_label: str = Field(default="", description="graph only, 'quantity / unit', e.g. 'l / cm'")
    y_label: str = Field(default="", description="graph only, as x_label")
    x_max: float = Field(default=0, description="graph only: right end of the x axis (axes start at 0)")
    y_max: float = Field(default=0, description="graph only: top of the y axis")
    points: list[list[float]] = Field(default_factory=list, description="graph only: [[x, y], ...] plotted as "
                                                                         "crosses; [] for grid")
    line: Literal["straight", "curve", "none"] = Field(default="none", description="graph only: line drawn "
                                                                                   "through the points")
    # circuit only
    # Gemini's response schema rejects an empty string as a choice (400 INVALID_ARGUMENT), so "none" means unused.
    supply: Literal["cell", "battery", "dc", "ac", "none"] = Field(default="none", description="circuit only")
    series: list[str] = Field(default_factory=list, description="circuit only: components in the main loop after "
                                                                "the supply, e.g. 'switch', 'resistor R1', 'ammeter'")
    parallel: list[list[str]] = Field(default_factory=list, description="circuit only: 2+ branches between two "
                                                                        "junctions, each a list of components")
    voltmeters: list[str] = Field(default_factory=list, description="circuit only: labels of components with a "
                                                                    "voltmeter across them, e.g. ['R1']")
    # scale only
    instrument: Literal["ruler", "thermometer", "measuring_cylinder", "burette", "gas_syringe", "ammeter", "voltmeter", "newton_meter", "none"] = \
        Field(default="none", description="scale only")
    scale_min: float = Field(default=0, description="scale only")
    scale_max: float = Field(default=0, description="scale only")
    major_step: float = Field(default=0, description="scale only: numbered divisions")
    minor_per_major: int = Field(default=0, description="scale only: small divisions per numbered one")
    reading: float = Field(default=0, description="scale only: the value it shows")
    unit: str = Field(default="", description="scale only")


class Part(BaseModel):
    label: str = Field(description="(a), (b)(i), (b)(ii) ...")
    text: str = Field(description="The question part, in Cambridge style")
    marks: int = Field(description="Equals the number of mark_points")
    answer: Literal["lines", "value", "table", "grid", "space", "none"] = Field(
        description="lines: dotted lines; value: one line 'symbol = ..... unit'; table: fill blanks in the table; "
                    "grid: plot on the figure; space: blank box for a drawing; none: tick or circle in the text")
    lines: int = Field(description="lines only: how many dotted lines (1-4); else 0")
    prefix: str = Field(description="value only: printed before the line, e.g. 'T ='; else ''")
    unit: str = Field(description="value only: unit after the line, '' if the student writes it")
    figure: int = Field(description="Number of the figure this part uses (1, 2 ...); 0 if none")
    working: str = Field(description="Calculations only: one arithmetic expression for the correct value, "
                                     "e.g. 15.2/10; else ''")
    mark_points: list[str] = Field(description="One entry per mark, Cambridge mark scheme style; add accept/"
                                               "ignore/ecf notes inside the entry")


class GenStructured(BaseModel):
    """One structured IGCSE question (several parts) built around one investigation or context."""
    model_config = ALL_REQUIRED
    model_config = ALL_REQUIRED
    context: str = Field(description="Opening description of the investigation, before part (a)")
    table: list[list[str]] = Field(default_factory=list,
                                   description="Optional Table 1: first row = headings 'quantity / unit'; "
                                               "'' marks a cell the student fills in. [] if none")
    figures: list[Figure] = Field(default_factory=list, description="Fig. 1, Fig. 2 ... in order; [] if none")
    parts: list[Part]
    skills: list[str] = Field(description="Skills assessed, from the list given")
    subpoints: list[str] = Field(description="Syllabus codes this question assesses, from the list given")
    difficulty: int = Field(description="1 easier, 2 standard, 3 harder")
    summary: str = Field(description="Under 60 words: what the question covers part by part (for teachers)")


class GenStructuredBatch(BaseModel):
    questions: list[GenStructured]
