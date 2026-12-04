from datetime import datetime

from fpdf import FPDF

OBJECTIF_ECHANGES = 8


def _pdf_debase(titre: str) -> FPDF:
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("helvetica", "B", 16)
    pdf.multi_cell(0, 9, titre)
    pdf.set_font("helvetica", "", 9)
    pdf.set_text_color(120)
    pdf.cell(
        0,
        6,
        f"Genere le {datetime.now():%d/%m/%Y a %H:%M}",
        new_x="LMARGIN",
        new_y="NEXT",
    )
    pdf.ln(4)
    pdf.set_text_color(0)
    return pdf


def _section(pdf: FPDF, titre: str):
    pdf.set_font("helvetica", "B", 12)
    pdf.multi_cell(0, 7, titre)
    pdf.set_font("helvetica", "", 11)


def _liste(pdf: FPDF, items: list, vide: str = "Aucun"):
    if not items:
        pdf.multi_cell(0, 6, vide)
        return
    for item in items:
        pdf.multi_cell(0, 6, f"- {item}")


def _sortie(pdf: FPDF) -> bytes:
    return bytes(pdf.output())


def pdf_analyse(analyse: dict) -> bytes:
    pdf = _pdf_debase("JobCoach - Resultat de l'analyse")

    _section(pdf, "Note de correspondance")
    pdf.set_font("helvetica", "B", 20)
    pdf.cell(0, 12, f"{analyse['note_matching']}/100", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("helvetica", "", 11)
    pdf.ln(4)

    _section(pdf, "Points forts")
    _liste(pdf, analyse.get("forces", []))
    pdf.ln(3)

    _section(pdf, "Competences manquantes")
    _liste(pdf, analyse.get("competences_manquantes", []))

    return _sortie(pdf)


def pdf_entretien(historique: list[dict], offre_texte: str = "") -> bytes:
    pdf = _pdf_debase("JobCoach - Rapport d'entretien")

    if offre_texte:
        _section(pdf, "Offre d'emploi")
        pdf.set_font("helvetica", "", 10)
        extrait = offre_texte[:1500]
        pdf.multi_cell(0, 5, extrait + ("..." if len(offre_texte) > 1500 else ""))
        pdf.ln(3)

    _section(pdf, f"Echanges ({len(historique)})")
    for i, echange in enumerate(historique, 1):
        fb = echange.get("feedback") or {}
        pdf.set_font("helvetica", "B", 11)
        pdf.multi_cell(0, 7, f"Echange {i}")
        pdf.set_font("helvetica", "B", 10)
        pdf.multi_cell(0, 6, "Question :")
        pdf.set_font("helvetica", "", 10)
        pdf.multi_cell(0, 5, echange["question"])
        pdf.set_font("helvetica", "B", 10)
        pdf.multi_cell(0, 6, "Reponse :")
        pdf.set_font("helvetica", "", 10)
        pdf.multi_cell(0, 5, echange["reponse"])
        if fb:
            pdf.set_font("helvetica", "B", 10)
            pdf.multi_cell(
                0, 6, f"Note : {fb.get('note', '-')}/5"
            )
            pdf.set_font("helvetica", "", 10)
            pdf.multi_cell(0, 5, fb.get("feedback", ""))
            axes = fb.get("axes_amelioration") or []
            if axes:
                pdf.multi_cell(0, 5, "Axes d'amelioration :")
                _liste(pdf, axes)
        pdf.ln(3)

    return _sortie(pdf)
