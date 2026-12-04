# JobCoach

Agent simulateur d'entretien et optimiseur de CV.

## Fonctionnalites
- Analyse croisee CV (PDF ou TXT) vs offre d'emploi (texte) : points forts, competences manquantes, note de matching.
- Simulation d'entretien : un recruteur pose les questions une par une (mode technique, RH ou mixte), avec fin automatique.
- Feedback en direct : note /5 + axes d'amelioration apres chaque reponse.
- Bilan final : note globale, points forts/faibles et conseil personnalise.

## Installation
```
pip install -r requirements.txt
copy .env.example .env   # puis renseigne GOOGLE_API_KEY
```

## Lancement
```
.venv\Scripts\Activate.ps1
streamlit run app.py
```

## Structure
- `app.py` : interface Streamlit (chat + panneau feedback).
- `agent/config.py` : chargement cle API + modele Gemini.
- `agent/cv_extractor.py` : `extraire_texte_cv(chemin_pdf)`.
- `agent/analyzer.py` : `analyser_cv_offre(cv, offre)`.
- `agent/interviewer.py` : `premiere_question`, `question_suivante`.
- `agent/evaluator.py` : `evaluer_reponse_candidat(question, reponse, contexte)`.
- `agent/prompts.py` : prompts systeme.

## Limites (MVP)
- Pas de scraping d'URL d'offre (texte colle uniquement).
- Pas d'OCR pour les PDF scannes.