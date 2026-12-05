# Déploiement JobCoach (React + FastAPI)

## Architecture

- **Backend** : FastAPI (`backend/main.py`) exposant `/api/*` — utilise les modules `agent/` (Gemini).
- **Frontend** : React + Vite (`frontend/`) — build statique.

## 1. Backend sur Render (gratuit)

1. Render.com → **New → Web Service** → connecte le repo GitHub.
2. Configuration :
   - **Root Directory** : laisser vide (repo root)
   - **Build Command** : `pip install -r requirements.txt`
   - **Start Command** : `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`
3. **Environment Variables** :
   ```
   GOOGLE_API_KEY = <ta clé>
   GEMINI_MODEL = gemini-2.5-flash
   ALLOWED_ORIGINS = https://<ton-frontend>.vercel.app,https://<ton-frontend>.onrender.com
   ```
4. Deploy → note l'URL : `https://jobcoach-api.onrender.com`

> Le free tier s'endort après ~15 min d'inactivité (cold start ~30-60s au prochain appel).

## 2. Frontend sur Vercel ou Render Static (gratuit)

### Option A — Vercel (recommandé pour Vite)

1. Vercel.com → **Add New → Project** → importe le repo.
2. Configuration :
   - **Root Directory** : `frontend`
   - **Build Command** : `npm run build`
   - **Output Directory** : `dist`
3. **Environment Variable** :
   ```
   VITE_API_URL = https://jobcoach-api.onrender.com
   ```
4. Deploy → `https://jobcoach.vercel.app`

### Option B — Render Static Site

1. Render → **New → Static Site** → repo, root `frontend`.
2. Build : `npm install && npm run build`, publish `dist`.
3. Même variable `VITE_API_URL` dans les env vars du site.

## 3. Vérification

- `GET https://<api>/api/health` → `{"status":"ok"}`
- Ouvrir le frontend, importer un CV + offre, lancer l'analyse.

## Développement local

```powershell
# terminal 1 — backend
.venv\Scripts\python -m uvicorn backend.main:app --port 8000

# terminal 2 — frontend
cd frontend
npm run dev   # http://localhost:5173 (proxy /api -> :8000)
```
