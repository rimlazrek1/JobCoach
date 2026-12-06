# -*- coding: utf-8 -*-
"""Contenu du rapport — chapitres 3 et 4."""
from generer_rapport import h1, h2, h3, p, puces, numerote, tableau, citation, pagebreak
from docx.shared import Pt, RGBColor
NOIR = RGBColor(0, 0, 0)


def _style_runs(par):
    for r in par.runs:
        r.font.name = "Times New Roman"; r.font.size = Pt(11); r.font.color.rgb = NOIR


def partie2(doc):
    # ================= CHAPITRE 3 =================
    h1(doc, "Chapitre 3 — Architecture et décisions techniques (Étape 3)")

    h2(doc, "3.1. Architecture générale")
    p(doc, "L'architecture de JobCoach est une architecture trois tiers classique, adaptée aux applications LLM :")
    puces(doc, [
        "Tier présentation : application React (Vite) servie en fichiers statiques, responsable de l'interface, de la navigation et de l'état de session côté client.",
        "Tier traitement : API REST FastAPI exposant sept endpoints, qui valide les entrées (modèles Pydantic), orchestre les modules agent et renvoie des réponses JSON ou des fichiers PDF.",
        "Tier données/externe : aucun stockage local ; les données transitent par session et l'intelligence est déléguée à l'API Gemini (modèle gemini-2.5-flash).",
    ])
    p(doc, "Un point d'architecture notable : en production, le backend FastAPI sert directement le build statique du frontend (dossier frontend/dist). Cette décision permet un déploiement en un seul service — une seule URL, aucun problème de CORS, aucun coût supplémentaire — tout en conservant la séparation stricte des rôles en développement (Vite sur :5173 avec proxy /api vers :8000).")

    h2(doc, "3.2. Choix du modèle de langage")
    p(doc, "Plusieurs options ont été comparées pour la couche de génération :")
    tableau(doc, "Tableau 3.1 — Comparaison des options de modèle",
        ["Option", "Avantages", "Inconvénients", "Verdict"],
        [
            ["Gemini API (google-genai)", "Gratuit en free tier, excellent français, multimodal (lit les PDF scannés), JSON structuré, rapide", "Dépendance externe, limites de débit free tier", "Retenu"],
            ["OpenAI API", "Très bonne qualité, SDK mature", "Payant sans free tier viable, clés coûteuses pour un projet étudiant", "Écarté"],
            ["Modèle local (Ollama)", "Gratuit illimité, aucune dépendance réseau", "Nécessite un GPU/CPU puissant, qualité inférieure en français, impossible à héberger gratuitement", "Écarté"],
            ["Autre chatbot grand public (ChatGPT)", "Zéro développement", "Pas d'API officielle fiable pour ce usage, pas de contrôle des prompts, non automatisable", "Écarté (contrainte du sujet)"],
        ])
    p(doc, "Le choix de Gemini est motivé par trois arguments : (1) le free tier permet un projet 100 % gratuit, (2) la capacité multimodale du modèle permet de traiter les PDF scannés sans moteur OCR externe, ce qui simplifie considérablement la chaîne d'extraction, et (3) le SDK officiel google-genai est stable et documenté.")
    p(doc, "Le modèle utilisé est gemini-2.5-flash, configurable via la variable d'environnement GEMINI_MODEL, ce qui permet de changer de modèle sans toucher au code (testabilité et évolutivité).")

    h2(doc, "3.3. Choix du framework backend")
    p(doc, "Le cahier des charges initial suggérait Streamlit pour l'interface. Après implémentation, il est apparu que Streamlit impose un DOM figé et un contrôle visuel limité : bulles de chat approximatives, impossibilité d'un vrai design moderne, scroll non maîtrisable, rechargements de page completes à chaque interaction. Ces limites ont motivé une migration vers une architecture découplée :")
    numerote(doc, [
        "Backend : FastAPI, framework Python asynchrone léger, idéal pour exposer une API REST consommée par un frontend JavaScript. Alternative écartée : Flask, synchrone et moins adapté aux appels I/O externes (API Gemini).",
        "Frontend : React avec Vite, pour un contrôle total du rendu (bulles de chat, jauges, animations, états de chargement par bouton). Alternative écartée : un second framework Python type Reflex, moins mature pour ce niveau de finition.",
    ])
    p(doc, "Cette migration a été réalisée en conservant intégralement la couche agent (module agent/), ce qui démontre la qualité de la séparation des responsabilités : seule la couche de présentation a changé, la logique métier est restée identique.")

    h2(doc, "3.4. Choix du framework frontend")
    p(doc, "React + Vite a été retenu pour : la réactivité (état de session sans rechargement), l'écosystème (fetch natif, composants réutilisables), la légèreté (build statique de ~228 Ko gzippé à ~71 Ko) et la simplicité de déploiement (fichiers statiques servis par le backend). Next.js a été écarté car le SEO et le rendu serveur ne sont pas nécessaires pour une application à session unique derrière authentification légère.")

    h2(doc, "3.5. Absence de base de données")
    p(doc, "Aucune base de données n'a été retenue, par choix argumenté :")
    puces(doc, [
        "Le besoin est un usage ponctuel : un candidat prépare UN entretien pour UNE offre. La durée de vie utile des données est la durée de la session (quelques dizaines de minutes).",
        "Les données sont personnelles (CV complet) : ne pas les persister réduit la surface de risque RGPD et évite toute question de conservation/suppression.",
        "Une base de données (même SQLite) ajouterait une dépendance, des migrations et de la complexité pour un bénéfice nul à ce stade.",
        "L'état est géré côté client React (useState) et transmis à chaque appel API ; le backend est stateless, ce qui le rend trivialement scalable et simple à héberger.",
    ])
    p(doc, "Cette décision est cohérente avec le statut MVP : si une évolution vers des comptes utilisateurs ou un historique des sessions était souhaitée, l'ajout d'une base (PostgreSQL) resterait possible sans remettre en cause l'architecture, car le backend est déjà isolé.")

    h2(doc, "3.6. Stratégie de génération et gestion du contexte")
    p(doc, "La qualité des réponses du chatbot repose entièrement sur le prompt engineering. Chaque module agent dispose de son prompt système spécialisé :")
    puces(doc, [
        "Extraction OCR : « Extrais le texte brut de ce document, en conservant la structure et les accents, sans commentaire. »",
        "Analyse : demande un JSON strict avec les clés note_matching, forces, competences_manquantes, suggestions_optimisation ; la note est forcée à 100 si aucune compétence ne manque (règle métier implémentée en code, pas laissée au modèle).",
        "Entretien : le prompt impose le rôle de recruteur exigeant, des questions ciblées une par une, une durée cible de 8 échanges et un arrêt propre.",
        "Évaluation : note /5, feedback constructif et axes d'amélioration, en s'appuyant sur le contexte du poste.",
    ])
    p(doc, "La gestion du contexte est assurée par l'historique des échanges, transmis à chaque appel /api/interview/next sous forme de liste structurée {question, reponse}. Le modèle reçoit ainsi l'intégralité de la conversation et produit la question suivante ou le signal de fin (termine: true). Cette approche « contexte complet » est simple et fiable pour des entretiens courts ; pour des conversations plus longues, un mécanisme de résumé glissant serait nécessaire (voir perspectives).")

    h2(doc, "3.7. Sécurité et gestion des erreurs")
    p(doc, "La sécurité repose sur trois principes : (1) la clé API Gemini est stockée dans une variable d'environnement côté serveur, jamais dans le code ni côté client ; (2) le backend est stateless, chaque requête est validée par des modèles Pydantic qui rejettent les entrées malformées ; (3) les CORS sont restreints aux origines explicitement autorisées via ALLOWED_ORIGINS. Les erreurs sont capturées par un middleware central (_erreur) qui renvoie une HTTPException 500 avec un message propre, sans fuite de stack trace.")
    p(doc, "Côté UX, chaque appel long affiche un état de chargement sur le bouton concerné (le bouton est désactivé et son libellé change), ce qui empêche les doubles soumissions et informe l'utilisateur même s'il a scrollé loin du haut de page — un problème réel identifié lors des tests utilisateurs.")

    # ================= CHAPITRE 4 =================
    h1(doc, "Chapitre 4 — Réalisation et implémentation")

    h2(doc, "4.1. Stack technologique retenue")
    tableau(doc, "Tableau 4.1 — Stack technologique",
        ["Couche", "Technologie", "Rôle"],
        [
            ["Frontend", "React 18 + Vite", "Interface utilisateur, état de session"],
            ["Backend", "FastAPI + Uvicorn", "API REST, validation, orchestration"],
            ["Agent IA", "google-genai (Gemini 2.5 Flash)", "Génération, analyse, évaluation"],
            ["Extraction PDF", "pypdf + fallback Gemini (OCR)", "Texte des CV, y compris scannés"],
            ["Export PDF", "fpdf2 + polices DejaVu embarquées", "Rapports analyse et entretien"],
            ["Hébergement", "Railway (free plan)", "Un seul service : API + frontend statique"],
            ["Versioning", "Git + GitHub", "Historique, déploiement continu"],
        ])

    h2(doc, "4.2. Module d'extraction du CV (OCR)")
    p(doc, "Le module agent/cv_extractor.py accepte trois formes d'entrée : bytes (fichier uploadé), chemin de fichier local, et objets fichier Streamlit/FastAPI (rétrocompatibilité). La stratégie d'extraction est en deux temps :")
    numerote(doc, [
        "Tentative d'extraction classique avec pypdf : rapide et gratuite pour les PDF « nés numériques ».",
        "Si le texte extrait est vide ou quasi vide (PDF scanné, image), bascule vers l'OCR par Gemini : le document est envoyé comme pièce jointe au modèle avec un prompt d'extraction de texte brut. Gemini lit nativement les PDF scannés, ce qui évite d'installer Tesseract et un moteur OCR local.",
    ])
    p(doc, "Cette double stratégie a été testée avec un PDF-image généré artificiellement : le texte (« CV de Test - Développeur Python, 5 ans, Django, FastAPI ») a été correctement extrait, validant l'approche. Le coût est un appel API supplémentaire, acceptable pour un usage occasionnel.")

    h2(doc, "4.3. Module d'analyse croisée")
    p(doc, "Le module agent/analyzer.py (fonction analyser_cv_offre) envoie le CV et l'offre à Gemini avec un prompt exigeant une sortie JSON structurée. Le post-traitement en code garantit la cohérence métier : si la liste des compétences manquantes est vide, la note_matching est forcée à 100 quelle que soit la valeur proposée par le modèle — évitant les notes incohérentes comme « 100/100 mais 2 compétences manquantes ».")
    p(doc, "Le résultat contient : note_matching (0-100), forces (liste), competences_manquantes (liste), justification (texte), suggestions_optimisation (3 à 6 conseils concrets : mots-clés exacts de l'offre à intégrer, reformulations chiffrées, sections à renforcer). Ce dernier champ a été ajouté suite à un retour utilisateur demandant explicitement une aide à l'optimisation du CV — le tout sans ajouter de fonctionnalité externe, conformément à la contrainte « un seul chatbot ».")

    h2(doc, "4.4. Module de simulation d'entretien")
    p(doc, "Le module agent/interviewer.py expose deux fonctions : premiere_question(cv, offre) qui ouvre l'entretien par une question ciblée, et question_suivante(historique, offre) qui analyse la dernière réponse et produit la suivante — ou le signal de fin. Le prompt système impose : rôle de recruteur exigeant mais professionnel, questions adaptées au couple CV/offre, une progression logique (présentation, technique, situationnel, questions candidat), et une cible de 8 échanges.")
    p(doc, "La borne de fin est double : le modèle peut renvoyer termine=true, et le frontend compte les échanges pour arrêter proprement à OBJECTIF_ECHANGES=8. Cette redondance évite les entretiens infinis si le modèle ne s'arrête pas.")

    h2(doc, "4.5. Module d'évaluation et de feedback")
    p(doc, "Le module agent/evaluator.py (evaluer_reponse_candidat) reçoit la question, la réponse et un contexte (offre) et produit : une note de 1 à 5, un feedback constructif en une à deux phrases, et une liste d'axes d'amélioration concrets. L'évaluation est affichée dans l'interface sous forme de bulle de feedback associée à chaque échange, et agrégée dans le rapport PDF final.")

    h2(doc, "4.6. Export PDF")
    p(doc, "Le module agent/pdf_export.py utilise fpdf2 avec des polices TTF DejaVu Sans embarquées dans agent/fonts/ — un choix délibéré après un bug réel : les polices core PDF (helvetica) ne gèrent pas les accents et certains caractères (—, …, «»), ce qui provoquait des FPDFUnicodeEncodingException en production Linux. Les polices DejaVu couvrent tout le latin étendu et garantissent un rendu identique sur Windows et Linux.")
    p(doc, "Deux gabarits sont fournis : pdf_analyse (note, justification, points forts, compétences manquantes, suggestions) et pdf_entretien (offre, liste des échanges avec questions, réponses, notes et feedbacks). Tous les libellés sont accentués en français, et le texte est normalisé (NFKC) avant rendu pour éviter les artefacts d'encodage.")

    h2(doc, "4.7. API REST et interface React")
    p(doc, "Le backend expose sept endpoints REST :")
    numerote(doc, [
        "GET /api/health — vérification de santé (statut + présence de la clé API).",
        "POST /api/analyze — analyse CV texte + offre (JSON).",
        "POST /api/analyze-file — analyse avec upload multipart (PDF/TXT) ; renvoie aussi le texte extrait pour pré-remplir le CV.",
        "POST /api/interview/start — première question de l'entretien.",
        "POST /api/interview/next — question suivante ou fin, à partir de l'historique.",
        "POST /api/evaluate — évaluation d'une réponse (feedback immédiat).",
        "POST /api/export/analyse et /api/export/entretien — génération des PDF.",
    ])
    p(doc, "Le frontend React organise l'expérience en trois pages (saisie, résultat, entretien) avec une navigation par onglets en haut. Les données (cvTexte, offre, analyse, historique) sont conservées dans l'état React au niveau de App.jsx, ce qui permet de naviguer entre les étapes sans perte. L'interface reprend les codes visuels d'une messagerie : bulles blanches pour le recruteur, bulles dégradées pour le candidat, jauge de progression, badges d'étape. Chaque action longue (analyse, démarrage, envoi de réponse) affiche un état de chargement localisé sur le bouton — corrigeant un problème UX réel où un message global en haut de page était invisible après scroll.")

    h2(doc, "4.8. Gestion de version")
    p(doc, "Le projet est versionné sous Git sur GitHub (dépôt privé rimlazrek1/JobCoach). Les commits suivent les jalons du projet : spécification initiale (v1 Streamlit), migration React+FastAPI, correctifs OCR/PDF, polish UX, puis déploiement. Le .gitignore exclut .env (secret), .venv, node_modules et caches — la clé API n'a jamais été commitée. Le déploiement Railway est déclenché automatiquement à chaque push sur main, ce qui assure une traçabilité complète code ↔ production.")
