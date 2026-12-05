# JobCoach

Agent simulateur d'entretien et optimiseur de CV.

Architecture : **frontend React (Vite)** + **backend FastAPI** + API Gemini.
Le backend sert le build React : **une seule URL** en production.
Voir `DEPLOYMENT.md` pour le deploiement.

**Version locale :** `cd frontend && npm run dev` (React, proxy `/api`) +
`.venv\Scripts\python run.py` (backend), ou `streamlit run app.py` (interface Streamlit alternative).

**Version en ligne :** https://jobcoach-app.streamlit.app (Streamlit) —
la version React+FastAPI est deployee sur Railway (voir `DEPLOYMENT.md`).

## Fonctionnalites
- Analyse croisee CV (PDF ou TXT, y compris PDF scannes via Gemini) vs offre d'emploi (texte) : points forts, competences manquantes, note de matching /100 avec justification, et suggestions concretes d'optimisation du CV.
- Simulation d'entretien : un recruteur pose les questions une par une, avec barre de progression (8 echanges) et fin automatique.
- Feedback en direct : note /5 + axes d'amelioration affiches sous chaque reponse.
- Export PDF : analyse et rapport d'entretien complet (questions, reponses, notes, feedbacks).
- Interface claire moderne (cartes, bulles de chat, etats de chargement par bouton), navigation en 3 etapes sans perte de donnees.

## Installation
```
pip install -r requirements.txt
```

Renseigne `GOOGLE_API_KEY` dans `.env` (copier `.env.example`).

## Lancement
```
# Backend (port 8000)
.venv\Scripts\python run.py

# Frontend (terminal 2)
cd frontend
npm run dev
```
Puis ouvrir http://localhost:5173

## Structure
- `app.py` : interface Streamlit (alternative, meme logique agent).
- `backend/main.py` : API FastAPI (`/api/analyze`, `/api/interview/*`, `/api/evaluate`, `/api/export/*`).
- `frontend/` : app React + Vite (UI principale).
- `agent/` : logique agent (prompts, Gemini, PDF).
- `run.py` : point d'entrée de production (uvicorn, lit `PORT`).
- `Procfile` / `Dockerfile` / `render.yaml` : configs de déploiement.
- `DEPLOYMENT.md` : guide de déploiement (Railway, Render + Vercel).

## Limites (MVP)
- Pas de scraping d'URL d'offre (texte colle uniquement).
- Les PDF scannes passent par un appel API supplementaire (plus lent).
- Donnees conservees en memoire de session uniquement (pas de base de donnees).
