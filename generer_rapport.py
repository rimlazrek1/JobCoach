# -*- coding: utf-8 -*-
"""Genere le rapport PFE JobCoach en .docx (Times New Roman, noir)."""
import docx
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NOIR = RGBColor(0, 0, 0)


def style_doc(doc):
    st = doc.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(11)
    st.font.color.rgb = NOIR
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    pf = st.paragraph_format
    pf.line_spacing = 1.0
    pf.space_after = Pt(4)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    for name, size in [("Heading 1", 15), ("Heading 2", 13), ("Heading 3", 12)]:
        h = doc.styles[name]
        h.font.name = "Times New Roman"
        h.font.size = Pt(size)
        h.font.bold = True
        h.font.color.rgb = NOIR
        h.paragraph_format.space_before = Pt(14)
        h.paragraph_format.space_after = Pt(8)
        h.paragraph_format.line_spacing = 1.15


def add_page_number(par):
    run = par.add_run()
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    run._r.addnext(fld)


def footer_page(doc):
    section = doc.sections[0]
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    r._r.addnext(fld)
    for run in p.runs:
        run.font.name = "Times New Roman"
        run.font.size = Pt(10)


def cover(doc):
    for _ in range(4):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture("emsi-logo.png", width=Cm(4))
    for _ in range(6):
        doc.add_paragraph()
    lignes = [
        ("RAPPORT DE PROJET DE FIN D'ÉTUDES", 16, True),
        ("", 12, False),
        ("Conception et déploiement d'un chatbot intelligent", 16, True),
        ("de préparation aux entretiens d'embauche", 16, True),
        ("", 12, False),
        ("JobCoach — Agent simulateur d'entretien et optimiseur de CV", 13, False),
        ("", 12, False),
        ("", 12, False),
        ("Réalisé par : Rim Lazrek", 13, False),
        ("Classe : 5IASR3 G1", 13, False),
        ("", 12, False),
        ("Encadré par : Madame Hasnaa Chaabi", 13, False),
        ("", 12, False),
        ("Matière : Intelligence Artificielle Générative Textuelle", 13, False),
        ("Année universitaire : 2026 / 2027", 13, False),
    ]
    for texte, taille, gras in lignes:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(texte)
        r.font.name = "Times New Roman"
        r.font.size = Pt(taille)
        r.font.bold = gras
        r.font.color.rgb = NOIR
    doc.add_page_break()


def h1(doc, t):
    doc.add_heading(t, level=1)


def h2(doc, t):
    doc.add_heading(t, level=2)


def h3(doc, t):
    doc.add_heading(t, level=3)


def p(doc, t):
    par = doc.add_paragraph(t)
    par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return par


def puces(doc, items):
    for it in items:
        par = doc.add_paragraph(it, style="List Bullet")
        par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for r in par.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)
            r.font.color.rgb = NOIR


def numerote(doc, items):
    for i, it in enumerate(items, 1):
        par = doc.add_paragraph(f"{i}. {it}", style="List Number")
        par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY


def tableau(doc, titre, entetes, lignes):
    p(doc, titre).runs[0].bold = True
    t = doc.add_table(rows=1, cols=len(entetes))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, e in enumerate(entetes):
        c = t.rows[0].cells[i]
        c.text = e
        for r in c.paragraphs[0].runs:
            r.font.bold = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
            r.font.color.rgb = NOIR
    for ligne in lignes:
        cells = t.add_row().cells
        for i, v in enumerate(ligne):
            cells[i].text = str(v)
            for r in cells[i].paragraphs[0].runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(11)
                r.font.color.rgb = NOIR
    doc.add_paragraph()


def citation(doc, texte):
    par = doc.add_paragraph()
    par.paragraph_format.left_indent = Cm(1)
    par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = par.add_run(texte)
    r.italic = True
    r.font.size = Pt(11)


def pagebreak(doc):
    doc.add_page_break()


def main():
    from contenu_1 import partie1
    from contenu_2 import partie2
    from contenu_3 import partie3

    doc = Document()
    style_doc(doc)
    footer_page(doc)

    cover(doc)
    partie1(doc)
    partie2(doc)
    partie3(doc)

    sortie = "Rapport_PFE_JobCoach_Rim_Lazrek.docx"
    doc.save(sortie)
    print("Genere :", sortie)


if __name__ == "__main__":
    main()
