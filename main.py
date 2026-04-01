from fastapi import FastAPI
from fastapi.responses import FileResponse
from sqlalchemy import func
from sqlalchemy.orm import Session

from models import engine, Turn
from schemas import TurnCreate, TurnOut, PersonStats, DayStats, StatsResponse

app = FastAPI(title="tokenTrack")

@app.post("/api/track", response_model=TurnOut, status_code=201)
def create_turn(data: TurnCreate):
    with Session(engine) as db:
        turn = Turn(
            session_id=data.session_id,
            email=data.email,
            started_at=data.started_at,
            ended_at=data.ended_at,
            duration_ms=data.duration_ms,
            num_tool_calls=data.num_tool_calls,
            num_messages=data.num_messages,
            input_chars=data.input_chars,
            output_chars=data.output_chars,
            thinking_chars=data.thinking_chars,
            prompt_preview=data.prompt_preview,
        )
        db.add(turn)
        db.commit()
        db.refresh(turn)
        return turn


@app.get("/api/stats", response_model=StatsResponse)
def get_stats():
    with Session(engine) as db:
        people_rows = (
            db.query(
                Turn.email,
                func.count().label("total_turns"),
                func.avg(Turn.duration_ms).label("avg_duration_ms"),
                func.sum(Turn.input_chars).label("total_input_chars"),
                func.sum(Turn.output_chars).label("total_output_chars"),
                func.sum(Turn.thinking_chars).label("total_thinking_chars"),
                func.sum(Turn.num_tool_calls).label("total_tool_calls"),
            )
            .group_by(Turn.email)
            .order_by(func.count().desc())
            .all()
        )

        people = [
            PersonStats(
                email=r.email,
                total_turns=r.total_turns,
                avg_duration_ms=float(r.avg_duration_ms or 0),
                total_input_chars=int(r.total_input_chars or 0),
                total_output_chars=int(r.total_output_chars or 0),
                total_thinking_chars=int(r.total_thinking_chars or 0),
                total_tool_calls=int(r.total_tool_calls or 0),
            )
            for r in people_rows
        ]

        recent_rows = db.query(Turn).order_by(Turn.id.desc()).limit(50).all()

        date_col = func.date(Turn.started_at)
        daily_rows = (
            db.query(
                date_col.label("date"),
                func.count().label("total_turns"),
                func.sum(Turn.duration_ms).label("total_duration_ms"),
                func.sum(Turn.input_chars).label("total_input_chars"),
                func.sum(Turn.output_chars).label("total_output_chars"),
            )
            .filter(Turn.started_at.isnot(None))
            .group_by(date_col)
            .order_by(date_col.desc())
            .limit(30)
            .all()
        )

        daily = [
            DayStats(
                date=str(r.date),
                total_turns=r.total_turns,
                total_duration_ms=int(r.total_duration_ms or 0),
                total_input_chars=int(r.total_input_chars or 0),
                total_output_chars=int(r.total_output_chars or 0),
            )
            for r in daily_rows
        ]

        return StatsResponse(people=people, recent_turns=recent_rows, daily=daily)


@app.get("/api/turns", response_model=list[TurnOut])
def list_turns():
    with Session(engine) as db:
        return db.query(Turn).order_by(Turn.id.desc()).all()


@app.get("/")
def dashboard():
    return FileResponse("static/index.html")
