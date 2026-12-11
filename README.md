# Vishnu Sahasranamam — Orbital Knowledge Graph

An orbital knowledge graph of the Vishnu Sahasranamam, built with Antigravity.

**Live site:** https://vishnu-sahasranamam-kg.vercel.app

## Project structure

- `frontend/` — web client
- `backend/` — FastAPI server
- `api/` — API routes
- `render.yaml` — Render deployment config for the backend
- `vercel.json` — Vercel deployment config for the frontend
- `Dockerfile` — container build

## Running locally

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r ../requirements.txt
uvicorn main:app --host 127.0.0.1 --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## License

MIT. See [LICENSE](LICENSE).
