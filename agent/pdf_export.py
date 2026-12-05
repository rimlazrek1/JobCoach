import os
import unicodedata
from datetime import datetime

from fpdf import FPDF

OBJECTIF_ECHANGES = 8

_DOSSIER_POLICES = os.path.join(os.path.dirname(__file__), "fonts")

POLICES_CANDIDATES = [
    {
        "": os.path.join(_DOSSIER_POLICES, "DejaVuSans.ttf"),
        "B": os.path.join(_DOSSIER_POLICES, "DejaVuSans-Bold.ttf"),
    },
    {
        "": r"C:\Windows\Fonts\arial.ttf",
        "B": r"C:\Windows\Fonts\arialbd.ttf",
    },
]


def _font(pdf: FPDF) -> str:
    return getattr(pdf, "_police_nom", "helvetica")


def _mc(pdf: FPDF, hauteur: float, texte: str):
    texte = unicodedata.normalize("NFKC", str(texte))
    texte = "".join(ch for ch in texte if ord(ch) < 0x10000)
    if _font(pdf) == "helvetica":
        texte = texte.encode("latin-1", errors="replace").decode("latin-1")
    pdf.multi_cell(
        0, hauteur, texte, new_x="LMARGIN", new_y="NEXT"
    )


def _police(pdf: FPDF) -> str:
    """Retourne le nom de la police a utiliser (Unicode si possible)."""
    for candidate in POLICES_CANDIDATES:
        if all(os.path.exists(p) for p in candidate.values()):
            for style, chemin in candidate.items():
                pdf.add_font("doc", style, chemin)
            return "doc"
    return "helvetica"


def _pdf_debase(titre: str) -> FPDF:
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    police = _police(pdf)
    pdf.set_font(police, "B", 16)
    _mc(pdf, 9, titre)
    pdf.set_font(police, "", 9)
    pdf.set_text_color(120)
    _mc(pdf, 6, f"Genere le {datetime.now():%d/%m/%Y a %H:%M}")
    pdf.ln(4)
    pdf.set_text_color(0)
    pdf._police_nom = police
    return pdf


def _section(pdf: FPDF, titre: str):
    pdf.set_font(_font(pdf), "B", 12)
    _mc(pdf, 7, titre)
    pdf.set_font(_font(pdf), "", 11)


def _liste(pdf: FPDF, items: list, vide: str = "Aucun"):
    if not items:
        _mc(pdf, 6, vide)
        return
    for item in items:
        _mc(pdf, 6, f"- {item}")


def _sortie(pdf: FPDF) -> bytes:
    return bytes(pdf.output())


def pdf_analyse(analyse: dict) -> bytes:
    pdf = _pdf_debase("JobCoach - Resultat de l'analyse")

    _section(pdf, "Note de correspondance")
    pdf.set_font(_font(pdf), "B", 20)
    _mc(pdf, 12, f"{analyse['note_matching']}/100")
    pdf.set_font(_font(pdf), "", 11)
    pdf.ln(4)

    if analyse.get("justification"):
        _section(pdf, "Justification")
        _mc(pdf, 5, analyse["justification"])
        pdf.ln(3)

    _section(pdf, "Points forts")
    _liste(pdf, analyse.get("forces", []))
    pdf.ln(3)

    _section(pdf, "Competences manquantes")
    _liste(pdf, analyse.get("competences_manquantes", []))
    pdf.ln(3)

    suggestions = analyse.get("suggestions_optimisation") or []
    if suggestions:
        _section(pdf, "Suggestions d'optimisation du CV")
        _liste(pdf, suggestions)

    return _sortie(pdf)


def pdf_entretien(historique: list[dict], offre_texte: str = "") -> bytes:
    pdf = _pdf_debase("JobCoach - Rapport d'entretien")

    if offre_texte:
        _section(pdf, "Offre d'emploi")
        pdf.set_font(_font(pdf), "", 10)
        extrait = offre_texte[:1500]
        _mc(pdf, 5, extrait + ("..." if len(offre_texte) > 1500 else ""))
        pdf.ln(3)

    _section(pdf, f"Echanges ({len(historique)})")
    for i, echange in enumerate(historique, 1):
        fb = echange.get("feedback") or {}
        pdf.set_font(_font(pdf), "B", 11)
        _mc(pdf, 7, f"Echange {i}")
        pdf.set_font(_font(pdf), "B", 10)
        _mc(pdf, 6, "Question :")
        pdf.set_font(_font(pdf), "", 10)
        _mc(pdf, 5, echange["question"])
        pdf.set_font(_font(pdf), "B", 10)
        _mc(pdf, 6, "Reponse :")
        pdf.set_font(_font(pdf), "", 10)
        _mc(pdf, 5, echange["reponse"])
        if fb:
            pdf.set_font(_font(pdf), "B", 10)
            _mc(pdf, 6, f"Note : {fb.get('note', '-')}/5")
            pdf.set_font(_font(pdf), "", 10)
            _mc(pdf, 5, fb.get("feedback", ""))
            axes = fb.get("axes_amelioration") or []
            if axes:
                _mc(pdf, 5, "Axes d'amelioration :")
                _liste(pdf, axes)
        pdf.ln(3)

    return _sortie(pdf)
