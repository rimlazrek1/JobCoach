from .config import generer
from .prompts import EVALUATOR_PROMPT
from .utils import parse_json


def evaluer_reponse_candidat(
    question: str, reponse: str, contexte_poste: str
) -> dict:
    prompt = EVALUATOR_PROMPT.format(
        question=question, reponse=reponse, contexte=contexte_poste
    )
    data = parse_json(generer(prompt))

    data["note"] = max(1, min(5, int(data.get("note", 1))))
    data.setdefault("feedback", "")
    data.setdefault("axes_amelioration", [])
    return data
