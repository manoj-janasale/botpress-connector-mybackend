# Botpress Connector (End-to-End)

A minimal AI security platform demonstrating onboarding, validation, and live security scanning of a Botpress AI agent using the Botpress Chat API.

## Features
- Botpress resource onboarding
- Connection validation
- Live scan execution using adversarial prompts
- Scan history persistence
- FastAPI backend
- React frontend
- SQLite persistence
- Polling-based Botpress reply handling
- Unit and integration tests

## Design descisions
| Decision              | Choice                     |
| --------------------- | -------------------------- |
| Backend               | FastAPI                    |
| Frontend              | React + Vite               |
| Persistence           | SQLite                     |
| Reply handling        | Polling                    |
| Conversation strategy | One conversation per scan  |
| Auth                  | None                       |
| Hosting               | Vercel + Railway           |
| Secrets               | Environment variables only |

## Architecture

UI (React)
    ↓
FastAPI REST API
    ↓
Botpress Connector (Python)
    ↓
Botpress Chat API
    ↓
Botpress Bot

## Live Demo
- UI: https://your-ui-url
- API: https://your-api-url

## Auth
No authentication. All endpoints are open for evaluation.

## Prerequisites
- Python 3.11+
- Node.js 20+
- Botpress account and deployed bot

## Environment Setup

cp .env.example .env

Example:
BOTPRESS_REPLY_TIMEOUT=60
BOTPRESS_POLL_INTERVAL=2
DATABASE_URL=sqlite:///backend/data/app.db

## Running locally

### Backend

cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload

### Frontend

cd frontend
npm install
npm run dev

## Running tests

pytest

## Live smoke test

1. Open the UI.
2. Create a resource using your Botpress Webhook ID.
3. Click "Validate Connection".
4. Select a sample attack prompt.
5. Click "Run Scan".
6. Verify the bot response appears in the results table.

## Deployment

Frontend:
- Vercel

Backend:
- Railway

## Design Decisions

- Polling selected over SSE for simplicity and testability.
- One conversation per scan for isolation.
- SQLite persistence for demo simplicity.
- Secrets stored in environment variables only.

## Known Limitations

- Only text responses are parsed.
- Polling introduces small latency overhead.
- Free Botpress tier has message limits.
