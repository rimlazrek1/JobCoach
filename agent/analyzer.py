from .config import generer
from .prompts import ANALYSIS_PROMPT
from .utils import parse_json


def analyser_cv_offre(cv_texte: str, offre_texte: str) -> dict:
    prompt = ANALYSIS_PROMPT.format(cv=cv_texte, offre=offre_texte)
    data = parse_json(generer(prompt))

    data["note_matching"] = max(0, min(100, int(data.get("note_matching", 0))))
    data.setdefault("forces", [])
    data.setdefault("competences_manquantes", [])
    data.setdefault("justification", "")
    data.setdefault("suggestions_optimisation", [])
    if not data["competences_manquantes"]:
        data["note_matching"] = 100
        data["justification"] = (
            "Correspondance parfaite : aucune competence manquante "
            "par rapport a l'offre."
        )
    return data
