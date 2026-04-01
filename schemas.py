from datetime import datetime

from pydantic import BaseModel


class TurnCreate(BaseModel):
    session_id: str
    email: str
    started_at: datetime | None = None
    ended_at: datetime | None = None
    duration_ms: int = 0
    num_tool_calls: int = 0
    num_messages: int = 0
    input_chars: int = 0
    output_chars: int = 0
    thinking_chars: int = 0
    prompt_preview: str | None = None


class TurnOut(BaseModel):
    id: int
    session_id: str
    email: str
    started_at: datetime | None = None
    ended_at: datetime | None = None
    duration_ms: int
    num_tool_calls: int
    num_messages: int
    input_chars: int
    output_chars: int
    thinking_chars: int
    prompt_preview: str | None = None
    created_at: datetime

    model_config = {"from_attributes": True}


class PersonStats(BaseModel):
    email: str
    total_turns: int
    avg_duration_ms: float
    total_input_chars: int
    total_output_chars: int
    total_thinking_chars: int
    total_tool_calls: int


class DayStats(BaseModel):
    date: str
    total_turns: int
    total_duration_ms: int
    total_input_chars: int
    total_output_chars: int


class StatsResponse(BaseModel):
    people: list[PersonStats]
    recent_turns: list[TurnOut]
    daily: list[DayStats]
