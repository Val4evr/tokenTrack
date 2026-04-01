# tokenTrack

A lightweight FastAPI server that tracks Claude Code token usage across my dev team.  Built as the final project for Python 3.

## What it does

A Claude Code stop hook fires at the end of every AI turn, parses the
session JSONL transcript client side, and POSTs per-turn
metrics (content chars, tool calls, duration) to this server. The server
stores everything in PostgreSQL and serves a live dashboard.

## Stack

- **Framework:** FastAPI
- **Database:** PostgreSQL (managed by Railway) with Alembic migrations
- **Frontend:** Single-page HTML dashboard with Chart.js (served from `/`)
- **Hosting:** Railway

## Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/api/track` | Receives turn data from the Claude Code hook |
| GET | `/api/stats` | Returns aggregated stats for the dashboard |
| GET | `/` | Serves the HTML dashboard |

