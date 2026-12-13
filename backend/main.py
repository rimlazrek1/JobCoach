import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from agent.analyzer import analyser_cv_offre
from agent.cv_extractor import extraire_texte_cv
from agent.evaluator import evaluer_reponse_candidat
from agent.interviewer import premiere_question, question_suivante
from agent.pdf_export import pdf_analyse, pdf_entretien

load_dotenv()

app = FastAPI(title="JobCoach API")

ALLOWED_ORIGINS = os.getenv(
    "ALLOWED_ORIGINS", "http://localhost:5173"
).split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AnalyseRequest(BaseModel):
    cv_texte: str
    offre_texte: str


class Echange(BaseModel):
    question: str
    reponse: str


class EntretienRequest(BaseModel):
    historique: list[Echange]
    offre_texte: str


class EvaluationRequest(BaseModel):
    question: str
    reponse: str
    contexte: str


class DebutRequest(BaseModel):
    cv_texte: str
    offre_texte: str


class ExportAnalyseRequest(BaseModel):
    analyse: dict


class ExportEntretienRequest(BaseModel):
    historique: list[Echange]
    offre_texte: str


def _erreur(exc: Exception) -> HTTPException:
    return HTTPException(status_code=500, detail=str(exc))


# Vérifie l'état de l'API
@app.get("/api/health")
def health():
    from agent.config import GOOGLE_API_KEY

    return {
        "status": "ok",
        "gemini_key": bool(GOOGLE_API_KEY),
    }


# Analyse un CV et une offre d'emploi
@app.post("/api/analyze")
def analyze(req: AnalyseRequest):
    try:
        return analyser_cv_offre(req.cv_texte, req.offre_texte)
    except Exception as exc:
        raise _erreur(exc)


# Analyse un fichier CV et une offre d'emploi
@app.post("/api/analyze-file") 
async def analyze_file(
    fichier: UploadFile = File(...), offre: str = Form(...)
):
    try:
        cv_texte = extraire_texte_cv(
            await fichier.read(), nom_fichier=fichier.filename
        )
        analyse = analyser_cv_offre(cv_texte, offre)
    except Exception as exc:
        raise _erreur(exc)
    return {"cv_texte": cv_texte, "analyse": analyse}


# Démarre une simulation d'entretien
@app.post("/api/interview/start")
def interview_start(req: DebutRequest):
    try:
        return {"question": premiere_question(req.cv_texte, req.offre_texte)}
    except Exception as exc:
        raise _erreur(exc)


# Continue une simulation d'entretien
@app.post("/api/interview/next")
def interview_next(req: EntretienRequest):
    try:
        return question_suivante(
            [e.model_dump() for e in req.historique], req.offre_texte
        )
    except Exception as exc:
        raise _erreur(exc)


# Évalue une réponse à une question d'entretien
@app.post("/api/evaluate")
def evaluate(req: EvaluationRequest):
    try:
        return evaluer_reponse_candidat(
            req.question, req.reponse, req.contexte
        )
    except Exception as exc:
        raise _erreur(exc)



# Exporte une analyse en PDF
@app.post("/api/export/analyse")
def export_analyse(req: ExportAnalyseRequest):
    try:
        return Response(
            content=pdf_analyse(req.analyse),
            media_type="application/pdf",
            headers={"Content-Disposition": "attachment; filename=jobcoach_analyse.pdf"},
        )
    except Exception as exc:
        raise _erreur(exc)



# Exporte un entretien en PDF
@app.post("/api/export/entretien")
def export_entretien(req: ExportEntretienRequest):
    try:
        historique = [e.model_dump() for e in req.historique]
        return Response(
            content=pdf_entretien(historique, req.offre_texte),
            media_type="application/pdf",
            headers={"Content-Disposition": "attachment; filename=jobcoach_entretien.pdf"},
        )
    except Exception as exc:
        raise _erreur(exc)


# Frontend statique (build React) — optionnel, présent en production
DIST_DIR = Path(__file__).resolve().parent.parent / "frontend" / "dist"
if DIST_DIR.exists():
    assets_dir = DIST_DIR / "assets"
    if assets_dir.exists():
        app.mount("/assets", StaticFiles(directory=assets_dir), name="assets")

    @app.get("/{full_path:path}", include_in_schema=False)
    def spa(full_path: str):
        if full_path.startswith("api/"):
            raise HTTPException(status_code=404)
        fichier = DIST_DIR / full_path
        if full_path and fichier.is_file():
            return FileResponse(fichier)
        return FileResponse(DIST_DIR / "index.html")
