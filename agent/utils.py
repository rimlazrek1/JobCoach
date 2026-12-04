import json
import re


def parse_json(text: str) -> dict:
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise RuntimeError(f"Reponse du modele non parsable: {text[:200]}")
    return json.loads(match.group(0))


def formater_historique(historique: list[dict]) -> str:
    """historique: liste de {"question": str, "reponse": str}"""
    lignes = []
    for i, echange in enumerate(historique, 1):
        lignes.append(f"{i}. Question: {echange['question']}")
        lignes.append(f"   Reponse: {echange['reponse']}")
    return "\n".join(lignes)
