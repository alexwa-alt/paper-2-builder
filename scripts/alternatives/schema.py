"""The shapes the AI must answer in (structured output). Every field is required (Claude limits optional fields)."""
from typing import Literal

from pydantic import BaseModel, Field


class Quantity(BaseModel):
    name: str = Field(description="Short variable name used in `expression`: letters/digits/underscore, e.g. m, v1, t")
    old: float = Field(description="Its value in the ORIGINAL question, in the unit shown there")
    new: float = Field(description="Its value in this variant, in the same unit")
    unit: str = Field(description="The unit as written in the question, e.g. 'kg'")


class NumberVariant(BaseModel):
    stem: str = Field(description="The new question wording, with the new values")
    options: list[str] = Field(description="Exactly 4 options in order A-D, no letters, same format as the original")
    answer: Literal["A", "B", "C", "D"] = Field(description="The correct option: the SAME letter as in the original")
    quantities: list[Quantity] = Field(description="Every input value you changed (all of them in `expression`)")
    expression: str = Field(description="One arithmetic expression using the quantity names that gives the correct "
                                        "option's number in the options' unit, e.g. 0.5*m*v**2. Functions allowed: "
                                        "sqrt, sin, cos, tan, asin, acos, atan, log, log10, exp, radians, degrees, abs; "
                                        "constant pi")


class NumberBatch(BaseModel):
    applicable: bool = Field(description="False if the question is not a calculation with four plain numeric options")
    reason: str = Field(description="If not applicable, why, in under 20 words; otherwise ''")
    variants: list[NumberVariant] = Field(description="The requested variants ([] if not applicable)")


class NumberFixed(BaseModel):
    """A numeric variant corrected after it failed the checks."""
    applicable: bool = Field(description="False only if the checks cannot be met without changing what the question tests")
    reason: str = Field(description="Why not (under 20 words); '' if corrected")
    variant: NumberVariant = Field(description="The corrected variant: the same as the one given except for what the problems require")


class ContextVariant(BaseModel):
    stem: str = Field(description="The question rewritten in a new context")
    options: list[str] = Field(description="Exactly 4 options in order A-D, no letters")
    answer: Literal["A", "B", "C", "D"] = Field(description="The correct option: the SAME letter as in the original")
    setting: str = Field(description="The new context in under 10 words")


class ContextBatch(BaseModel):
    applicable: bool = Field(description="False if the question can't change context without changing its physics")
    reason: str = Field(description="If not applicable, why, in under 20 words; otherwise ''")
    variants: list[ContextVariant] = Field(description="The requested variants ([] if not applicable)")


class Solved(BaseModel):
    n: int = Field(description="Question number as given")
    working: str = Field(description="Your working, under 60 words")
    answer: Literal["A", "B", "C", "D"] = Field(description="The option you judge correct")
    unrealistic: str = Field(description="'' unless a value is unrealistic for the situation described (e.g. 'a cyclist at "
                                         "60 m/s'); then say which, in under 15 words")
    problem: str = Field(description="'' if the question is clear and has exactly one correct option; otherwise what is "
                                     "wrong (ambiguous, two correct options, none correct, not enough information)")


class SolveBatch(BaseModel):
    answers: list[Solved]
