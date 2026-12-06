# -*- coding: utf-8 -*-
"""Contenu du rapport — chapitres 5 a 9, conclusion, bibliographie, annexes."""
from generer_rapport import h1, h2, h3, p, puces, numerote, tableau, citation, pagebreak


def partie3(doc):
    # ================= CHAPITRE 5 =================
    h1(doc, "Chapitre 5 — Transférabilité et limites de généralisation (Étape 4)")

    h2(doc, "5.1. Ce qui est réutilisable tel quel")
    p(doc, "La couche agent (module agent/) est entièrement découplée de l'interface : elle ne connaît ni React ni FastAPI, seulement des fonctions Python et l'API Gemini. Elle est donc réutilisable dans n'importe quel autre frontend (mobile, Streamlit, autre API) sans modification. De même, les prompts système sont isolés dans agent/prompts.py : les adapter à un autre domaine (simulation d'entretien médical, coaching commercial, préparation à un examen) revient à modifier des textes, pas de la logique.")
    p(doc, "L'architecture client-serveur est générique : n'importe quel client capable d'appeler les endpoints /api/* peut consommer le service. Le contrat JSON est simple et documenté par les modèles Pydantic.")

    h2(doc, "5.2. Ce qui doit être adapté")
    puces(doc, [
        "Le domaine métier : les prompts supposent un contexte d'entretien d'embauche (CV, offre, compétences). Un autre cas d'usage (support client, tutorat) exigerait de nouveaux prompts et probablement de nouveaux champs de sortie.",
        "La langue : les prompts sont en français et le format de sortie JSON est décrit en français ; une version anglaise demanderait une adaptation linguistique complète.",
        "Le format d'entrée : l'extracteur gère PDF/TXT ; d'autres formats (DOCX, images seules) demanderaient des extensions (python-docx, OCR dédié).",
        "L'échelle d'évaluation : la note /5 et l'objectif de 8 échanges sont des choix calibrés pour cet usage ; d'autres contextes appelleraient d'autres échelles.",
    ])

    h2(doc, "5.3. Démonstration de transférabilité")
    p(doc, "La transférabilité a été démontrée de deux façons concrètes pendant le projet :")
    numerote(doc, [
        "Migration d'interface : le passage de Streamlit à React+FastAPI n'a nécessité aucune modification de la couche agent — preuve que la logique métier est bien découplée de la présentation. Seule l'interface a été réécrite.",
        "Changement de modèle : le modèle Gemini est configurable par variable d'environnement (GEMINI_MODEL) ; passer d'un flash à un pro ou à un futur modèle ne demande qu'un changement de configuration, pas de code.",
    ])
    p(doc, "En revanche, la généralisation à d'autres domaines reste partielle : les prompts sont spécialisés « entretiens d'embauche ». Le système ne prétend pas être un chatbot universel — c'est un agent ciblé, ce qui est cohérent avec le principe qu'un bon agent est défini par un besoin précis.")

    h2(doc, "5.4. Limites de généralisation identifiées")
    puces(doc, [
        "Contexte limité à la session : l'historique est conservé côté client ; un rechargement de page ou une nouvelle session repart de zéro. Pas de mémoire long terme.",
        "Dépendance à un service externe : si l'API Gemini est indisponible ou le quota dépassé, le système ne fonctionne plus (pas de mode dégradé local).",
        "Qualité dépendante du modèle : les notes et feedbacks sont ceux de Gemini ; ils ne sont pas garantis factuellement exacts (le modèle peut « halluciner » sur des compétences).",
        "Entrées non validées sémantiquement : le système fait confiance au texte collé ; un « CV » qui n'en est pas un produira une analyse sans signification.",
        "Pas de gestion multi-utilisateurs : l'état est par onglet/navigateur ; deux utilisateurs simultanés sur le même backend fonctionnent (backend stateless) mais sans isolation des sessions côté serveur.",
    ])
    pagebreak(doc)

    # ================= CHAPITRE 6 =================
    h1(doc, "Chapitre 6 — Documentation et guide utilisateur (Étape 5)")

    h2(doc, "6.1. Documentation technique")
    p(doc, "La documentation technique est répartie dans le dépôt Git :")
    puces(doc, [
        "README.md : présentation du projet, fonctionnalités, installation, lancement, structure des fichiers.",
        "DEPLOYMENT.md : architecture de déploiement, guide Railway (principal) et alternative Render+Vercel, vérification.",
        "Le code lui-même est commenté de manière sobre et les fonctions ont des noms explicites (analyser_cv_offre, premiere_question, evaluer_reponse_candidat).",
        "Le endpoint /api/health permet de vérifier instantanément que le service et la clé API fonctionnent.",
    ])
    p(doc, "Un autre ingénieur peut reproduire l'environnement en cinq commandes : cloner le dépôt, créer un venv, installer requirements.txt, renseigner GOOGLE_API_KEY dans .env, puis lancer run.py et npm run dev. Le build de production est un simple npm run build suivi du service Python — le Dockerfile documente le processus complet pour un déploiement conteneur.")

    h2(doc, "6.2. Guide utilisateur")
    p(doc, "Le parcours utilisateur est conçu pour être réalisable sans documentation :")
    numerode = numerote(doc, [
        "Sur la page d'accueil, coller le texte de l'offre d'emploi dans le champ prévu, importer le CV (PDF ou TXT) ou coller son texte, puis cliquer sur « Analyser ».",
        "Lire le résultat : note de correspondance, points forts, compétences manquantes, suggestions d'optimisation du CV. Exporter en PDF si besoin.",
        "Cliquer sur « Démarrer la simulation d'entretien » : le recruteur pose sa première question.",
        "Répondre dans le champ de saisie (Entrée ou bouton « Envoyer ») ; la note /5 et le feedback apparaissent, puis la question suivante.",
        "Après 8 échanges (ou fin anticipée), exporter le rapport d'entretien en PDF.",
    ])
    p(doc, "Les messages d'erreur guident l'utilisateur : champ vide, fichier absent, clé API manquante — chacun produit un message explicite en français. Les boutons affichent leur état de chargement (« Analyse en cours… », « Préparation de l'entretien… », « Évaluation… »), ce qui lève l'ambiguïté pendant les appels API de plusieurs secondes.")

    h2(doc, "6.3. Démonstration")
    p(doc, "La démonstration consiste en un parcours complet en moins de 10 minutes : import d'un CV PDF, collage d'une offre, analyse (note + suggestions), démarrage de l'entretien, réponses à 2-3 questions avec feedback, export PDF. Ce parcours a été répété plusieurs fois pendant les tests et est rejouable à volonté sur l'URL publique, ce qui satisfait l'exigence de « démonstration accessible ».")
    pagebreak(doc)

    # ================= CHAPITRE 7 =================
    h1(doc, "Chapitre 7 — Plan de tests, résultats et analyse des erreurs (Étape 6)")

    h2(doc, "7.1. Plan de tests")
    p(doc, "Les tests ont été menés selon trois catégories : tests fonctionnels (parcours nominaux), tests limites (entrées inhabituelles) et tests de robustesse (erreurs simulées). Chaque test a été exécuté manuellement sur l'environnement local puis sur l'environnement déployé.")
    tableau(doc, "Tableau 7.1 — Plan et résultats des tests",
        ["#", "Test", "Entrée / action", "Résultat attendu", "Résultat observé", "Statut"],
        [
            ["T1", "Analyse nominale", "CV texte + offre texte", "Note + listes + suggestions", "OK (note 85-100 selon scénario)", "Réussi"],
            ["T2", "Analyse avec PDF", "CV PDF + offre", "Texte extrait + analyse", "OK", "Réussi"],
            ["T3", "PDF scanné (OCR)", "PDF image sans texte", "Texte extrait via Gemini", "OK (texte correct)", "Réussi"],
            ["T4", "Compétences toutes présentes", "CV très aligné", "Note 100, pas de manques", "OK (note forcée à 100)", "Réussi"],
            ["T5", "CV vide / offre vide", "Champs vides", "Message d'erreur clair", "OK", "Réussi"],
            ["T6", "Entretien complet", "8 réponses", "Questions adaptées + fin propre", "OK", "Réussi"],
            ["T7", "Feedback réponse", "Réponse moyenne", "Note /5 + axes", "OK", "Réussi"],
            ["T8", "Export PDF analyse", "Bouton export", "PDF lisible, accents OK", "OK après fix polices", "Réussi*"],
            ["T9", "Export PDF entretien", "Bouton export", "PDF avec échanges", "OK", "Réussi"],
            ["T10", "Sans clé API", "GOOGLE_API_KEY absente", "Erreur propre, pas de crash", "OK (message clair)", "Réussi"],
            ["T11", "Double clic bouton", "Clics rapides", "Pas de double appel", "OK après fix état chargement", "Réussi*"],
            ["T12", "Caractères spéciaux PDF", "Texte avec accents/—/…", "Pas d'exception fpdf", "OK après polices DejaVu", "Réussi*"],
        ])
    p(doc, "* Tests qui ont révélé un bug en première exécution, corrigé puis repassé avec succès — analysés en §7.3.")

    h2(doc, "7.2. Résultats mesurables")
    puces(doc, [
        "Taux de réussite fonctionnel : 12/12 scénarios après corrections (100 %).",
        "Temps de réponse observé : analyse complète ~10-20 s, question d'entretien ~5-15 s, évaluation ~3-8 s (variable selon la charge de l'API Gemini).",
        "Taille du build frontend : ~228 Ko JS (71 Ko gzip), chargement quasi instantané.",
        "Coût : 0 € — API Gemini free tier + hébergement gratuit Railway.",
    ])

    h2(doc, "7.3. Analyse des erreurs rencontrées et corrections")
    p(doc, "Les tests ont mis en lumière plusieurs bugs réels, documentés ici car ils illustrent la démarche d'amélioration exigée :")
    numerote(doc, [
        "Upload PDF cassé en API : UploadFile.read() de FastAPI est asynchrone ; le code recevait une coroutine au lieu des bytes → refonte de cv_extractor pour accepter bytes/chemin/objets fichier, et await fichier.read() côté endpoint. Correction vérifiée par test end-to-end.",
        "Crash PDF sur caractères spéciaux : les polices core fpdf (latin-1) ne supportaient ni accents avancés ni —, …, «» → crash FPDFUnicodeEncodingException en production Linux où Arial Windows est absent. Correction : polices DejaVu Sans TTF embarquées dans le dépôt, normalisation Unicode du texte, codec de secours strict.",
        "404 sur /analyze-file en local : régression introduite lors de la config prod — API valait \"\" au lieu de \"/api\" → le frontend appelait une URL sans préfixe. Correction : API = \"/api\" en dev (proxy Vite), VITE_API_URL + \"/api\" en prod.",
        "Perte de scroll après chaque réponse : en Streamlit, st.rerun() rechargeait la page en haut → ajout d'un script de scroll ciblé ; devenu moot après migration React où l'état est préservé.",
        "Double clic nécessaire sur « Démarrer l'entretien » : pas un bug fonctionnel mais un problème d'attente invisible — la requête Gemini dure ~10 s sans retour visuel → états de chargement par bouton sur toutes les actions longues.",
        "Crash infini au déploiement Railway : la commande de démarrage custom passait $PORT littéralement à uvicorn → point d'entrée run.py lisant PORT en Python, protocole de démarrage simplifié (Procfile + start.sh).",
        "Clé API « manquante » après l'avoir ajoutée : la variable d'environnement Railway n'était pas encore propagée / nom à vérifier → endpoint /api/health exposant gemini_key:bool pour diagnostiquer sans exposer le secret.",
    ])
    p(doc, "Cette liste démontre que les tests réels — pas seulement les tests unitaires — sont indispensables : six des sept bugs n'étaient pas détectables par une simple relecture du code.")

    h2(doc, "7.4. Évaluation de la qualité des réponses")
    p(doc, "La pertinence des réponses a été évaluée qualitativement sur les scénarios testés : les analyses distinguent correctement forces et manques par rapport à l'offre ; les questions d'entretien sont ciblées sur le poste (ex. questions techniques Python/Django pour une offre backend) ; les notes /5 et feedbacks sont cohérents avec la qualité apparente des réponses. Des limites subsistent : le modèle peut parfois sur-évaluer une réponse vague, et la note de matching, bien que forcée à 100 sans manques, reste une estimation du LLM plutôt qu'une mesure objective — une limite inhérente aux systèmes LLM-based, à assumer dans le rapport.")
    pagebreak(doc)

    # ================= CHAPITRE 8 =================
    h1(doc, "Chapitre 8 — Stratégie et réalisation du déploiement")

    h2(doc, "8.1. Stratégie de déploiement")
    p(doc, "La stratégie retenue est un déploiement mutualisé gratuit en un seul service : le backend FastAPI sert l'API et les fichiers statiques du frontend buildé. Cette approche a été choisie après comparaison :")
    tableau(doc, "Tableau 8.1 — Options de déploiement évaluées",
        ["Option", "Coût", "Complexité", "Limites", "Verdict"],
        [
            ["Streamlit Cloud (initial)", "Gratuit", "Très simple", "UI Streamlit limitée, dépendance au framework", "Remplacé"],
            ["Render + Vercel (2 services)", "Gratuit", "Moyenne (CORS, 2 URLs, cold starts)", "Double config, domaine API séparé", "Alternative documentée"],
            ["Hugging Face Spaces", "Gratuit→payant", "Docker", "Docker/Gradio Spaces désormais réservés aux comptes PRO", "Écarté"],
            ["Railway (1 service)", "Gratuit (crédit d'usage)", "Simple (GitHub → deploy auto)", "Sleep après inactivité", "Retenu"],
        ])
    p(doc, "Le service Railway exécute run.py (uvicorn) qui lit le port injecté par la plateforme ; les variables d'environnement portent la clé API et le modèle. Chaque push sur main redéploie automatiquement — le déploiement est donc reproductible et versionné.")

    h2(doc, "8.2. Instructions de test pour les utilisateurs")
    p(doc, "Les instructions de test sont accessibles publiquement : README.md décrit l'installation locale et DEPLOYMENT.md documente la production. Pour un testeur, le parcours est : ouvrir l'URL publique → coller une offre → importer un CV → analyser → faire l'entretien → exporter les PDF. Aucun compte n'est requis : l'application est utilisable par quiconque possède l'URL, conformément au choix d'un déploiement « accessible au public cible ».")

    h2(doc, "8.3. Dispositif de remontée des problèmes")
    p(doc, "La remontée des problèmes s'appuie sur deux canaux : (1) les messages d'erreur explicites dans l'interface, qui permettent à l'utilisateur d'identifier la nature du problème (fichier, clé, réseau) ; (2) le dépôt GitHub, où les problèmes peuvent être signalés via les issues. Pour un contexte académique, ce dispositif est proportionné ; en production réelle, un formulaire de feedback ou un outil type Sentry serait préférable (voir perspectives).")

    h2(doc, "8.4. Limites du déploiement gratuit")
    puces(doc, [
        "Sleep après inactivité : le premier appel suivant une période de repos peut prendre 30-60 s (cold start). Contournement : « réveiller » le service avant une démo.",
        "Quota du free tier : les appels Gemini sont limités ; un usage intensif peut throttler. Acceptable pour un prototype/démo.",
        "Pas de HTTPS dédié ni de domaine personnalisé : l'URL *.up.railway.app suffit pour le besoin.",
        "Pas de monitoring : pas de logs centralisés ni d'alerting — limite assumée pour un projet académique.",
    ])
    pagebreak(doc)

    # ================= CHAPITRE 9 =================
    h1(doc, "Chapitre 9 — Bilan réflexif et perspectives (Étape 7)")

    h2(doc, "9.1. Hypothèses qui se sont révélées incorrectes")
    numerote(doc, [
        "Hypothèse : « Streamlit suffit pour une belle UI ». Réalité : le contrôle visuel est trop limité (DOM figé, scroll non maîtrisable, pas de vraies bulles de chat). La migration vers React a été nécessaire pour atteindre un rendu professionnel — un coût réel en temps, mais un gain UI significatif.",
        "Hypothèse : « les polices PDF standard gèrent les accents ». Réalité : latin-1 ne suffit pas pour —, …, «» et les rendus diffèrent Windows/Linux → polices TTF embarquées obligatoires.",
        "Hypothèse : « le déploiement gratuit est trivial ». Réalité : Render exige une carte, HF Spaces a rendu Docker payant, Railway a un piège de variable $PORT non expansé — trois déploiements pour aboutir.",
        "Hypothèse : « un agent = un chatbot ». Réalité : la valeur est dans la chaîne complète (extraction → analyse → jeu de rôle → évaluation → export), pas dans le chatbot seul.",
    ])

    h2(doc, "9.2. Ce qui a été appris")
    puces(doc, [
        "Le prompt engineering est un vrai travail d'ingénierie : formuler des sorties JSON strictes, gérer les cas limites (note 100 sans manques) et itérer sur la qualité demande autant de soin que le code.",
        "La séparation des couches paie : avoir isolé agent/ a permis de changer toute l'interface sans toucher à la logique — le meilleur investissement du projet.",
        "Les tests réels sur des cas limites (PDF scanné, caractères spéciaux, double clic, clé absente) revealed des bugs invisibles en relecture — six bugs sur sept.",
        "Les API LLM rendent accessibles des fonctionnalités qui étaient du ressort de la recherche il y a peu, mais introduisent dépendance, coût et non-déterminisme à assumer.",
    ])

    h2(doc, "9.3. Décisions qu'on modifierait")
    numerote(doc, [
        "Ajouter dès le départ une healthcheck et une observabilité minimale (logs structurés) — on a dû diagnostiquer le crash Railway à l'aveugle.",
        "Prévoir la pagination/résumé du contexte dès le début si l'entretien devait dépasser ~15 échanges.",
        "Mettre en place un mode dégradé (file d'attente, message « service lent ») plutôt que de laisser l'utilisateur face à un spinner de 20 s.",
        "Documenter les prompts dès le début dans un fichier dédié avec exemples d'entrées/sorties (partiellement fait via prompts.py).",
    ])

    h2(doc, "9.4. Ce qui doit rester sous contrôle humain")
    p(doc, "Conformément à l'esprit du sujet, certaines décisions ne doivent pas être déléguées au modèle : la validation des entrées (un « CV » doit être un vrai CV), la règle métier « pas de manques → note 100 » (appliquée en code, pas par le LLM), la borne de fin d'entretien (8 échanges), et toute décision à impact réel (recrutement, notation officielle). Le LLM propose et génère ; le code décide des invariants.")

    h2(doc, "9.5. Perspectives d'évolution")
    puces(doc, [
        "Comptes utilisateurs + historique des sessions (PostgreSQL) pour suivre la progression d'un candidat sur plusieurs offres.",
        "Mode audio/vidéo : simulation d'entretien avec reconnaissance vocale et analyse du langage non verbal.",
        "Personnalisation par profil : adapter le style du recruteur (technique/RH/management) au choix de l'utilisateur.",
        "Génération automatique de questions personnalisées par offre (RAG sur les descriptions de poste) plutôt que le prompt générique actuel.",
        "Export du CV optimisé : aller au-delà des suggestions pour produire une version retravaillée du CV.",
        "Évaluation multi-critères plus fine : structure de réponse (STAR), concret/chiffré, pertinence métier, avec grille notée.",
    ])
    pagebreak(doc)

    # ================= CONCLUSION =================
    h1(doc, "Conclusion générale")
    p(doc, "Ce projet a permis de concevoir, développer, déployer et évaluer JobCoach, un chatbot intelligent de préparation aux entretiens d'embauche répondant à un besoin réel et insuffisamment couvert. Le système combine avec succès trois capacités — analyse croisée CV/offre, simulation d'entretien en jeu de rôle et évaluation en temps réel — au sein d'une plateforme web moderne, accessible gratuitement en ligne.")
    p(doc, "La démarche a suivi les sept étapes exigées avec une traçabilité complète : le besoin a été caractérisé et justifié, les exigences spécifiées, chaque choix technique argumenté (Gemini pour le free tier et le multimodal, FastAPI+React pour la qualité d'interface, pas de BDD par choix de session), l'implémentation documentée module par module, la transférabilité analysée, la documentation produite, et les tests réels ont révélé et corrigé sept bugs significatifs.")
    p(doc, "Les résultats sont conformes aux objectifs : un système fonctionnel à 100 % sur les scénarios testés, une UX soignée, un déploiement gratuit en un seul service, et un rapport rendant compte honnêtement des limites (dépendance au LLM, contexte de session, coût des appels). JobCoach démontre qu'avec les outils actuels, un étudiant peut livrer en quelques semaines une application LLM réelle, déployée et utile — ce qui était du ressort de prototypes de recherche il y a encore peu.")
    p(doc, "Ce travail ouvre naturellement des perspectives d'enrichissement (comptes utilisateurs, audio, personnalisation avancée) qui pourraient faire l'objet d'un projet de continuation.")
    pagebreak(doc)

    # ================= BIBLIOGRAPHIE =================
    h1(doc, "Bibliographie et sitographie")
    p(doc, "Ouvrages et documentation :")
    puces(doc, [
        "Documentation officielle FastAPI — fastapi.tiangolo.com.",
        "Documentation React — react.dev.",
        "Documentation Google Gemini API / google-genai SDK — ai.google.dev, github.com/googleapis/python-genai.",
        "Documentation fpdf2 — pyfpdf.github.io/fpdf2.",
        "Documentation Railway — docs.railway.app.",
        "Documentation pypdf — pypi.org/project/pypdf.",
        "Prompt engineering guides — promptingguide.ai, Google AI prompting documentation.",
    ])
    p(doc, "Références académiques :")
    puces(doc, [
        "Brown et al., « Language Models are Few-Shot Learners », NeurIPS 2020 (fondements des LLM).",
        "Reynolds & McDonell, « Prompt Programming for Large Language Models », 2021.",
        "Livre blanc Google, « Gemini : a family of highly capable multimodal models », 2023.",
    ])
    pagebreak(doc)

    # ================= ANNEXES =================
    h1(doc, "Annexes")

    h2(doc, "Annexe A — Endpoints de l'API REST")
    p(doc, "GET /api/health — retourne {\"status\":\"ok\",\"gemini_key\":true|false}.")
    p(doc, "POST /api/analyze — corps {cv_texte, offre_texte} → {note_matching, forces, competences_manquantes, justification, suggestions_optimisation}.")
    p(doc, "POST /api/analyze-file — multipart (fichier, offre) → {cv_texte, analyse}.")
    p(doc, "POST /api/interview/start — corps {cv_texte, offre_texte} → {question}.")
    p(doc, "POST /api/interview/next — corps {historique:[{question,reponse}], offre_texte} → {termine, question}.")
    p(doc, "POST /api/evaluate — corps {question, reponse, contexte} → {note, feedback, axes_amelioration}.")
    p(doc, "POST /api/export/analyse — corps {analyse} → PDF.")
    p(doc, "POST /api/export/entretien — corps {historique, offre_texte} → PDF.")

    h2(doc, "Annexe B — Extrait du prompt d'analyse (agent/prompts.py)")
    p(doc, "Le prompt d'analyse impose au modèle : (a) une sortie JSON strict et rien d'autre, (b) les clés note_matching (entier 0-100), forces, competences_manquantes, justification, suggestions_optimisation, (c) des suggestions concrètes citant les mots-clés exacts de l'offre, (d) une note de 100 si aucune compétence ne manque. La règle « note 100 » est de plus garantie en code dans analyzer.py pour fiabiliser le contrat.")

    h2(doc, "Annexe C — Extrait du prompt d'entretien")
    p(doc, "Le prompt impose le rôle d'un recruteur exigeant mais professionnel, des questions ciblées une par une basées sur le couple CV/offre, une progression logique (présentation → technique → situationnel), une cible de 8 échanges et un signal de fin propre (termine=true). Le contexte complet de l'historique est fourni à chaque appel pour assurer la cohérence.")

    h2(doc, "Annexe D — Fichiers clés du projet")
    puces(doc, [
        "backend/main.py — API FastAPI (7 endpoints + serving statique).",
        "agent/analyzer.py — analyse croisée CV/offre.",
        "agent/interviewer.py — conduite de l'entretien.",
        "agent/evaluator.py — évaluation des réponses.",
        "agent/cv_extractor.py — extraction PDF + OCR Gemini.",
        "agent/pdf_export.py — génération des PDF (polices DejaVu).",
        "agent/prompts.py — prompts système de chaque module.",
        "frontend/src/App.jsx — interface React (3 pages, état de session).",
        "frontend/src/api.js — client API.",
        "run.py / Procfile — point d'entrée de production.",
        "Dockerfile — build conteneur multi-stage.",
        "DEPLOYMENT.md / README.md — documentation.",
    ])
