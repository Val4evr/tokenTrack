import os

from sqlalchemy import create_engine, Column, DateTime, Integer, String, func
from sqlalchemy.orm import declarative_base

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./local.db")

engine = create_engine(DATABASE_URL)
Base = declarative_base()


class Turn(Base):
    __tablename__ = "turns"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, nullable=False, index=True)
    email = Column(String, nullable=False, index=True)
    started_at = Column(DateTime, nullable=True)
    ended_at = Column(DateTime, nullable=True)
    duration_ms = Column(Integer, default=0)
    num_tool_calls = Column(Integer, default=0)
    num_messages = Column(Integer, default=0)
    input_chars = Column(Integer, default=0)
    output_chars = Column(Integer, default=0)
    thinking_chars = Column(Integer, default=0)
    prompt_preview = Column(String, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
