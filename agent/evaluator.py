from .config import generer
from .prompts import EVALUATOR_PROMPT
from .utils import parse_json


def evaluer_reponse_candidat(
    question: str, reponse: str, contexte_poste: str
) -> dict:
    """
    Évalue la réponse d'un candidat à une question d'entretien.
    
    Args:
        question: La question posée au candidat
        reponse: La réponse du candidat
        contexte_poste: Le contexte du poste
        
    Returns:
        Un dictionnaire contenant la note, le feedback et les axes d'amélioration
    """
    prompt = EVALUATOR_PROMPT.format(
        question=question, reponse=reponse, contexte=contexte_poste
    )
    data = parse_json(generer(prompt))

    data["note"] = max(1, min(5, int(data.get("note", 1))))
    data.setdefault("feedback", "")
    data.setdefault("axes_amelioration", [])
    return data
