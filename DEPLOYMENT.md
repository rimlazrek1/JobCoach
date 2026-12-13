# Déploiement JobCoach (React + FastAPI)

## Architecture

- **Backend** : FastAPI (`backend/main.py`) exposant `/api/*` — utilise les modules `agent/` (Gemini).
- **Frontend** : React + Vite (`frontend/`) — build statique.
- **Production** : le backend sert lui-même le build React (`frontend/dist`), donc **un seul service** suffit — pas de CORS, une seule URL.

## Déploiement actuel : Railway (gratuit)

1. [railway.app](https://railway.app) → login avec GitHub → **New Project → Deploy from GitHub repo** → `rimlazrek1/JobCoach`.
2. Railway détecte le `Procfile` : `web: python run.py` (`run.py` lit la variable `PORT` injectée par l'hébergeur).
3. **Variables** du service :
   ```
   GOOGLE_API_KEY = <ta clé Gemini>
   GEMINI_MODEL = gemini-2.5-flash   (optionnel)
   ```
4. Deploy → URL `https://web-production-f0f662f0.up.railway.app/` (frontend + API sur la même URL).

> Le free plan dort après quelques minutes d'inactivité ; le premier appel peut être lent (cold start).

## Développement local

```powershell
# terminal 1 — backend ( Sert aussi le build frontend s'il existe )
.venv\Scripts\python run.py          # ou : uvicorn backend.main:app --port 8000

# terminal 2 — frontend (hot reload)
cd frontend
npm run dev                          # http://localhost:5173 (proxy /api -> :8000)
```

## Alternative : deux services (Render + Vercel)

Si besoin de scaler le front et le back séparément :

- **Backend** sur Render : build `pip install -r requirements.txt`, start `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`, variables `GOOGLE_API_KEY`, `ALLOWED_ORIGINS=https://<frontend>.vercel.app`.
- **Frontend** sur Vercel : root directory `frontend`, variable `VITE_API_URL=https://<api>.onrender.com`.

## Vérification

- `GET https://<url>/api/health` → `{"status":"ok","gemini_key":true}`
- Ouvrir l'URL, importer un CV + offre, lancer l'analyse.
