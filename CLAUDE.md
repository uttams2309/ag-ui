# ag-ui

Full-stack conversational agent UI: a Next.js + CopilotKit frontend talking to a FastAPI
backend that streams Anthropic Claude responses over Server-Sent Events, following the
AG-UI protocol.

- **Repo:** `github.com/uttams2309/ag-ui`. 2 commits, ~2 uncommitted files.
- **State:** paused. Last commit 2026-04-29, "Include frontend code".

## Backend — `backend/`

FastAPI · uvicorn · `ag-ui-protocol` · `anthropic` · python-dotenv.
Streams SSE from `claude-sonnet-4-6`.

```sh
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
# .env:  ANTHROPIC_API_KEY=your-api-key
uvicorn main:app --reload
```

## Frontend — `frontend/`

Next.js with React and CopilotKit.

```sh
cd frontend
npm install
npm run dev        # next dev
npm run build      # next build
npm start          # next start
npm run lint
```

Run both; the frontend expects the backend's SSE endpoint to be up.

## Gotchas

- `backend/.env` with a live Anthropic key **exists on disk**. Gitignored; don't commit it.
- This folder is ~2.2 GB, essentially all `frontend/node_modules`. Nothing to worry about,
  but don't back it up — `npm install` rebuilds it.
- The model string `claude-sonnet-4-6` is pinned in the backend and dates from Apr 2026;
  if requests 404, that is the first thing to update.
- An orphaned Claude Code worktree (`.claude/worktrees/eloquent-cannon-b89e93`) was
  removed during the 2026-08-23 consolidation — it was a dead copy at the same commit as
  `main`. Its 2 unique files are at `archive/ag-ui-stale-worktree-unique/`.
