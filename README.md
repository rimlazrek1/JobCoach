---
title: JobCoach
sdk: docker
app_file: Dockerfile
---

# JobCoach

Agent simulateur d'entretien et optimiseur de CV.

Architecture : **frontend React (Vite)** + **backend FastAPI** + API Gemini.
Voir `DEPLOYMENT.md` pour le deploiement.

**Version locale :** `streamlit run app.py` (interface Streamlit alternative)
ou `uvicorn backend.main:app` + `cd frontend && npm run dev` (React).

**Version en ligne :** https://jobcoach-app.streamlit.app

## Fonctionnalites
- Analyse croisee CV (PDF ou TXT, y compris PDF scannes via Gemini) vs offre d'emploi (texte) : points forts, competences manquantes, note de matching /100 avec justification, et suggestions concretes d'optimisation du CV.
- Simulation d'entretien : un recruteur pose les questions une par une, avec barre de progression (8 echanges) et fin automatique.
- Feedback en direct : note /5 + axes d'amelioration affiches sous chaque reponse.
- Export PDF : analyse et rapport d'entretien complet (questions, reponses, notes, feedbacks).
- Theme sombre, navigation en 3 etapes sans perte de donnees.

## Installation
```
pip install -r requirements.txt
```

Renseigne `GOOGLE_API_KEY` dans `.env` (copier `.env.example`).

## Lancement
```
.venv\Scripts\Activate.ps1
streamlit run app.py
```
Puis ouvrir http://localhost:8501

## Structure
- `app.py` : interface Streamlit (alternative, meme logique agent).
- `backend/main.py` : API FastAPI (`/api/analyze`, `/api/interview/*`, `/api/evaluate`, `/api/export/*`).
- `frontend/` : app React + Vite (UI principale).
- `agent/` : logique agent (prompts, Gemini, PDF).
- `DEPLOYMENT.md` : guide de deploiement Render + Vercel.

## Limites (MVP)
- Pas de scraping d'URL d'offre (texte colle uniquement).
- Les PDF scannes passent par un appel API supplementaire (plus lent).
- Donnees conservees en memoire de session uniquement (pas de base de donnees).
