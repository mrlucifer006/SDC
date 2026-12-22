# The Siege of the Five Gates

A themed coding-contest platform built for a Software Development Club event. Players write code in the browser to clear five gates in order, with a live leaderboard and an admin dashboard.

## The gates

1. Gate of Pairs
2. Gate of Balance
3. Gate of Subarrays
4. Gate of Permutations
5. Gate of the Queens

## Features

- Monaco code editor with several languages
- Hidden test cases with partial scoring
- Leaderboard and per-player progress
- Tab-switch detection and copy/paste blocking, which admins can turn on or off
- Admin dashboard with submissions, statistics and player unlock
- Locust load test and starter Kubernetes manifests

## Tech stack

FastAPI, SQLModel, SQLite or PostgreSQL, React 19, TypeScript, Vite, Tailwind CSS, Docker Compose

## How to run

Back end, from the repo root:

```bash
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload       # http://localhost:8000/docs
```

Front end, in a second terminal:

```bash
cd frontend
npm install
npm run dev                             # http://localhost:5173
```

Or start everything with `docker compose up --build`. See [DEV_GUIDE.md](DEV_GUIDE.md) for more.

## Notes

- Built for a club event, so review it before reusing it.
- **Submitted code runs directly on the server, without a sandbox.** Judge0 is in the Compose file but isn't connected yet. Only run this with people you trust.
- Change the seeded admin account and the default secrets before hosting it.
