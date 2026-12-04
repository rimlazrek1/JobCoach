import streamlit as st

from agent.analyzer import analyser_cv_offre
from agent.cv_extractor import extraire_texte_cv
from agent.evaluator import evaluer_reponse_candidat
from agent.interviewer import premiere_question, question_suivante

st.set_page_config(page_title="JobCoach", layout="wide")

st.markdown(
    """
    <style>
    html, body, .stApp { background: #0b1220 !important; color: #e5e7eb; }
    .stApp { background: #0b1220; }
    h1, h2, h3, h4, h5, h6, p, span, label, .stMarkdown, li { color: #e5e7eb; }
    .block-container { padding-top: 2rem; max-width: 1200px; }
    [data-baseweb="input"] input, [data-baseweb="textarea"] textarea,
    textarea, input[type="text"] {
        background: #1e293b !important; color: #e5e7eb !important;
        border-color: #334155 !important;
    }
    [data-baseweb="select"] > div { background: #1e293b !important; color: #e5e7eb !important; }
    .stChatInput input { background: transparent !important; color: #e5e7eb !important; }
    .stAlert, .stAlert > div { background: #1e293b !important; color: #e5e7eb !important; }
    .stAlert p, .stAlert span { color: #e5e7eb !important; }
    .stExpander { background: #111827; border: 1px solid #334155; border-radius: 10px; }
    .stMetric { background: #111827; border: 1px solid #334155; border-radius: 12px; padding: .8rem; }
    .hero {
        background: linear-gradient(135deg, #1e3a8a 0%, #4f46e5 100%);
        color: white; padding: 1.6rem 2rem; border-radius: 16px;
        margin-bottom: 1.5rem; margin-top: 3.5rem;
    }
    .hero h1 { color: white !important; margin: 0; font-size: 1.9rem; }
    .hero p { margin: .3rem 0 0; opacity: .9; color: #e0e7ff !important; }
    .bubble-recruteur {
        background: #1e1b4b; border-left: 4px solid #818cf8;
        border-radius: 12px; padding: .7rem 1rem; margin-bottom: .6rem;
    }
    .bubble-candidat {
        background: #052e22; border-left: 4px solid #34d399;
        border-radius: 12px; padding: .7rem 1rem; margin-bottom: .6rem;
    }
    .bubble-label { font-size: .78rem; font-weight: 700; text-transform: uppercase;
        letter-spacing: .04em; margin-bottom: .25rem; }
    .lbl-rec { color: #a5b4fc; } .lbl-cand { color: #6ee7b7; }
    .fb-card {
        background: #111827; border: 1px solid #334155; border-radius: 14px;
        padding: 1rem 1.2rem;
    }
    .note-badge {
        display: inline-block; padding: .15rem .7rem; border-radius: 999px;
        font-weight: 700; color: white; font-size: .9rem;
    }
    .score-bar { height: 8px; border-radius: 999px; background: #334155; overflow: hidden; }
    .score-fill { height: 100%; border-radius: 999px;
        background: linear-gradient(90deg, #ef4444, #f59e0b, #10b981); }
    .step-tag {
        display: inline-block; background: #312e81; color: #c7d2fe;
        border-radius: 999px; padding: .2rem .8rem; font-size: .8rem;
        font-weight: 700; margin-bottom: .8rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- État ----------
ETAT_DEFAUT = {
    "cv_texte": None,
    "offre_texte": None,
    "analyse": None,
    "question": None,
    "historique": [],
    "dernier_feedback": None,
    "entretien_termine": False,
}
for cle, valeur in ETAT_DEFAUT.items():
    st.session_state.setdefault(cle, valeur)


def badge_note(note, max_note=5):
    pct = max(0, min(100, int(note / max_note * 100)))
    if pct >= 70:
        couleur = "#10b981"
    elif pct >= 45:
        couleur = "#f59e0b"
    else:
        couleur = "#ef4444"
    return (
        f'<span class="note-badge" style="background:{couleur}">'
        f"{note}/{max_note}</span>"
    )


def bulle(recruteur, texte):
    if recruteur:
        html = (
            '<div class="bubble-recruteur"><div class="bubble-label lbl-rec">'
            "Recruteur</div>" + texte + "</div>"
        )
    else:
        html = (
            '<div class="bubble-candidat"><div class="bubble-label lbl-cand">'
            "Toi</div>" + texte + "</div>"
        )
    st.markdown(html, unsafe_allow_html=True)


def liste_ou_vide(items):
    return "\n".join(f"- {x}" for x in items) if items else "_Aucun._"


# ---------- En-tête ----------
st.markdown(
    '<div class="hero"><h1>JobCoach</h1>'
    "<p>Simulateur d'entretien et optimiseur de CV. "
    "Analyse ton CV face à une offre, puis entraîne-toi avec un recruteur virtuel.</p></div>",
    unsafe_allow_html=True,
)

# =========================================================
# ÉTAPE 1 : CV + offre -> analyse
# =========================================================
if st.session_state.analyse is None:
    st.markdown('<span class="step-tag">ÉTAPE 1 / 2</span>', unsafe_allow_html=True)
    st.markdown("### Analyser ton CV")
    st.write(
        "Importe ton CV et colle le texte de l'offre d'emploi. "
        "L'agent calculera ton score de correspondance, tes points forts "
        "et les compétences manquantes."
    )

    with st.container(border=True):
        fichier_cv = st.file_uploader("CV (PDF ou TXT)", type=["pdf", "txt"])
        offre_texte = st.text_area(
            "Texte de l'offre d'emploi",
            height=180,
            placeholder="Colle ici le texte complet de l'offre...",
        )
        lancer = st.button("Analyser", type="primary", use_container_width=True)

    if lancer:
        if fichier_cv is None or not offre_texte.strip():
            st.warning("Fournis un CV et le texte de l'offre.")
        else:
            with st.spinner("Analyse en cours..."):
                try:
                    st.session_state.cv_texte = extraire_texte_cv(fichier_cv)
                    st.session_state.analyse = analyser_cv_offre(
                        st.session_state.cv_texte, offre_texte
                    )
                    st.session_state.offre_texte = offre_texte
                except Exception as exc:
                    st.error(f"Erreur d'analyse : {exc}")
            if st.session_state.analyse is not None:
                st.rerun()
    st.stop()

# =========================================================
# Analyse disponible : résumé + lancement simulation
# =========================================================
a = st.session_state.analyse

if st.session_state.question is None and not st.session_state.historique:
    # ---- Résultat de l'analyse ----
    st.markdown('<span class="step-tag">ÉTAPE 1 / 2</span>', unsafe_allow_html=True)
    st.markdown("### Résultat de l'analyse")

    note = a["note_matching"]
    st.markdown(
        f"**Note de correspondance :** {badge_note(note, 100)}",
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="score-bar"><div class="score-fill" '
        f'style="width:{note}%"></div></div>',
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Points forts**")
        st.markdown(liste_ou_vide(a["forces"]))
    with c2:
        st.markdown("**Compétences manquantes**")
        st.markdown(liste_ou_vide(a["competences_manquantes"]))

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Démarrer la simulation d'entretien", type="primary"):
        with st.spinner("Préparation de l'entretien..."):
            try:
                st.session_state.question = premiere_question(
                    st.session_state.cv_texte, st.session_state.offre_texte
                )
                st.session_state.historique = []
                st.session_state.dernier_feedback = None
                st.session_state.entretien_termine = False
            except Exception as exc:
                st.error(f"Erreur : {exc}")
        if st.session_state.question:
            st.rerun()
    st.stop()

# =========================================================
# ÉTAPE 2 : simulation d'entretien
# =========================================================
st.markdown('<span class="step-tag">ÉTAPE 2 / 2</span>', unsafe_allow_html=True)
st.markdown("### Simulation d'entretien")

with st.expander("Voir le résultat de l'analyse"):
    st.metric("Note de correspondance", f"{a['note_matching']}/100")
    st.markdown("**Points forts**")
    st.markdown(liste_ou_vide(a["forces"]))
    st.markdown("**Compétences manquantes**")
    st.markdown(liste_ou_vide(a["competences_manquantes"]))

col_chat, col_feedback = st.columns([3, 2])

with col_chat:
    for echange in st.session_state.historique:
        bulle(True, echange["question"])
        bulle(False, echange["reponse"])

    if st.session_state.question and not st.session_state.entretien_termine:
        bulle(True, st.session_state.question)
        reponse = st.chat_input("Ta réponse...")
        if reponse and reponse.strip():
            with st.spinner("Évaluation..."):
                try:
                    feedback = evaluer_reponse_candidat(
                        st.session_state.question,
                        reponse,
                        st.session_state.offre_texte,
                    )
                    st.session_state.historique.append(
                        {"question": st.session_state.question, "reponse": reponse}
                    )
                    st.session_state.dernier_feedback = feedback
                    suivant = question_suivante(
                        st.session_state.historique, st.session_state.offre_texte
                    )
                    if suivant["termine"] or not suivant["question"]:
                        st.session_state.entretien_termine = True
                        st.session_state.question = None
                    else:
                        st.session_state.question = suivant["question"]
                    st.rerun()
                except Exception as exc:
                    st.error(f"Erreur : {exc}")
    elif st.session_state.entretien_termine:
        st.success("Entretien terminé. Tu peux relancer une simulation.")
        if st.button("Relancer l'entretien"):
            with st.spinner("Préparation de l'entretien..."):
                try:
                    st.session_state.question = premiere_question(
                        st.session_state.cv_texte, st.session_state.offre_texte
                    )
                    st.session_state.historique = []
                    st.session_state.dernier_feedback = None
                    st.session_state.entretien_termine = False
                except Exception as exc:
                    st.error(f"Erreur : {exc}")
            if st.session_state.question:
                st.rerun()

with col_feedback:
    st.markdown("**Feedback en direct**")
    fb = st.session_state.dernier_feedback
    if fb:
        st.markdown(
            f'<div class="fb-card"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:.5rem">'
            f"<b>Dernière réponse</b>{badge_note(fb['note'])}</div>"
            f"<p style='margin:.3rem 0'>{fb['feedback']}</p>"
            f"<b>Axes d'amélioration</b>"
            f"<div style='margin-top:.3rem'>{liste_ou_vide(fb['axes_amelioration'])}</div>"
            "</div>",
            unsafe_allow_html=True,
        )
    else:
        st.info("Le feedback apparaîtra après chaque réponse.")
