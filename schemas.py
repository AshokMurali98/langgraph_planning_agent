from pydantic import BaseModel, Field, ConfigDict
from typing import Literal


class ToolArguments(BaseModel):
    model_config = ConfigDict(extra="forbid")

    expression: str | None = Field(
        description="Mathematical expression",
    )

    text: str | None = Field(
        description="Text for word counting",
    )


class PlanStep(BaseModel):
    model_config = ConfigDict(extra="forbid")

    step_id: int = Field(ge=1)

    description: str

    tool: Literal["calculator", "word_count"]

    arguments: ToolArguments


class Plan(BaseModel):
    model_config = ConfigDict(extra="forbid")

    steps: list[PlanStep]


class Review(BaseModel):
    model_config = ConfigDict(extra="forbid")

    completed: bool

    reason: str