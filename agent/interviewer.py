from .config import generer
from .prompts import FIRST_QUESTION_PROMPT, INTERVIEWER_SYSTEM, NEXT_QUESTION_PROMPT
from .utils import formater_historique, parse_json


def premiere_question(cv_texte: str, offre_texte: str) -> str:
    """
    Génère la première question d'entretien basée sur le CV et l'offre d'emploi.
    
    Args:
        cv_texte: Le texte du CV du candidat
        offre_texte: Le texte de l'offre d'emploi
        
    Returns:
        La première question d'entretien générée
    """
    prompt = FIRST_QUESTION_PROMPT.format(cv=cv_texte, offre=offre_texte)
    return generer(prompt, system_instruction=INTERVIEWER_SYSTEM)


def question_suivante(historique: list[dict], offre_texte: str) -> dict:
    """Retourne {"termine": bool, "question": str} a partir de tout l'historique."""
    prompt = NEXT_QUESTION_PROMPT.format(
        historique=formater_historique(historique), offre=offre_texte
    )
    data = parse_json(generer(prompt, system_instruction=INTERVIEWER_SYSTEM))
    return {
        "termine": bool(data.get("termine", False)),
        "question": str(data.get("question", "")).strip(),
    }
