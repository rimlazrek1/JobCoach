from .config import generer
from .prompts import ANALYSIS_PROMPT
from .utils import parse_json


def analyser_cv_offre(cv_texte: str, offre_texte: str) -> dict:
    """
    Analyse un CV par rapport à une offre d'emploi et retourne une analyse détaillée.
    
    Args:
        cv_texte (str): Le texte du CV à analyser
        offre_texte (str): Le texte de l'offre d'emploi
        
    Returns:
        dict: Dictionnaire contenant l'analyse complète avec les forces, compétences manquantes, note de matching, etc.
    """
    prompt = ANALYSIS_PROMPT.format(cv=cv_texte, offre=offre_texte)
    data = parse_json(generer(prompt))

    data["note_matching"] = max(0, min(100, int(data.get("note_matching", 0))))
    data.setdefault("forces", [])
    data.setdefault("competences_manquantes", [])
    data.setdefault("justification", "")
    data.setdefault("suggestions_optimisation", [])
    if not data["competences_manquantes"]:
        data["note_matching"] = 100
    return data
