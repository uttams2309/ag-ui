# AG-UI

A full-stack agent UI application built with Next.js on the frontend and FastAPI on the backend.

## Architecture

- **Frontend**: Next.js application using React and CopilotKit for a conversational agent interface.
- **Backend**: FastAPI server that streams responses using the Anthropic Claude API (`claude-sonnet-4-6`). It provides a Server-Sent Events (SSE) compatible endpoint for the agent.

## Prerequisites

- Node.js (for frontend)
- Python 3.9+ (for backend)
- Anthropic API Key

## Setup

### Backend

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Set your environment variables in `backend/.env`:
   ```
   ANTHROPIC_API_KEY=your-api-key
   ```
4. Run the server:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```

## Publishing to GitHub

To publish this project to GitHub, you can use the GitHub CLI (`gh`) or standard git commands:

1. Initialize git repository in the root directory:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. Create a repository on GitHub (using gh CLI):
   ```bash
   gh repo create ag-ui --public --source=. --remote=origin --push
   ```
   Or manually create the repository on GitHub and run:
   ```bash
   git remote add origin https://github.com/yourusername/ag-ui.git
   git branch -M main
   git push -u origin main
   ```
