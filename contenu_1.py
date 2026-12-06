# -*- coding: utf-8 -*-
"""Contenu du rapport — parties 1 a 3."""
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from generer_rapport import h1, h2, h3, p, puces, numerote, tableau, citation, pagebreak
NOIR = RGBColor(0, 0, 0)


def partie1(doc):
    # ---------- Page de titre intérieure ----------
    for _ in range(8):
        doc.add_paragraph()
    t = doc.add_paragraph()
    t.alignment = 1
    r = t.add_run("JobCoach")
    r.font.name = "Times New Roman"; r.font.size = Pt(28); r.font.bold = True; r.font.color.rgb = NOIR
    s = doc.add_paragraph()
    s.alignment = 1
    r = s.add_run("Conception et déploiement d'un chatbot intelligent de préparation aux entretiens d'embauche")
    r.font.name = "Times New Roman"; r.font.size = Pt(15); r.font.color.rgb = NOIR
    for _ in range(10):
        doc.add_paragraph()
    for txt in ["Rapport de Projet de Fin d'Études",
                "Réalisé par : Rim Lazrek — Classe 5IASR3 G1",
                "Encadré par : Madame Hasnaa Chaabi",
                "Matière : Intelligence Artificielle Générative Textuelle — 2026/2027"]:
        q = doc.add_paragraph(); q.alignment = 1
        rr = q.add_run(txt); rr.font.name = "Times New Roman"; rr.font.size = Pt(13); rr.font.color.rgb = NOIR
    pagebreak(doc)

    # ---------- Dédicace ----------
    h1(doc, "Dédicace")
    p(doc, "À mes parents, pour leur soutien constant et leurs sacrifices tout au long de mon parcours.")
    p(doc, "À mes enseignants et à Madame Hasnaa Chaabi, pour la qualité de leur encadrement et pour m'avoir transmis les bases de l'intelligence artificielle générative.")
    p(doc, "À mes camarades de classe, pour les échanges, l'entraide et les moments partagés pendant ces années de formation.")
    p(doc, "À tous ceux qui croient que la technologie peut rendre les services plus accessibles et plus humains.")
    pagebreak(doc)

    # ---------- Remerciements ----------
    h1(doc, "Remerciements")
    p(doc, "Je tiens à exprimer ma profonde gratitude à Madame Hasnaa Chaabi, mon encadrante, pour son suivi rigoureux, sa disponibilité et la richesse de ses conseils tout au long de ce projet. Ses remarques ont grandement contribué à la qualité technique et rédactionnelle de ce travail.")
    p(doc, "Je remercie également l'École Mohammadia d'Ingénieurs (EMSI) pour les conditions d'apprentissage offertes, ainsi que l'ensemble du corps professoral pour la qualité de la formation dispensée en intelligence artificielle.")
    p(doc, "Un remerciement particulier à Google pour la mise à disposition de l'API Gemini, qui a rendu possible la réalisation de ce projet dans le temps imparti.")
    pagebreak(doc)

    # ---------- Résumé ----------
    h1(doc, "Résumé")
    p(doc, "Ce rapport présente la conception, le développement, le déploiement et l'évaluation de JobCoach, un chatbot intelligent destiné à aider les candidats dans leur préparation aux entretiens d'embauche. Le système analyse un CV par rapport à une offre d'emploi — en texte ou en PDF, y compris les documents scannés grâce à la reconnaissance multimodale de Gemini — puis simule un entretien interactif où un agent joue le rôle d'un recruteur exigeant. Chaque réponse du candidat est évaluée en temps réel sur une échelle de 1 à 5 avec des axes d'amélioration, et un rapport complet est exportable en PDF.")
    p(doc, "L'architecture retenue repose sur un frontend React (Vite) et un backend FastAPI qui exposent une API REST consommée par l'interface. Toute la logique agentique est centralisée dans des modules Python dédiés (prompts, extraction de texte, analyse, entretien, évaluation) et s'appuie sur l'API Gemini de Google. Le déploiement est réalisé sur une plateforme d'hébergement mutualisé gratuit, où le backend sert directement le build statique du frontend, offrant une URL unique sans gestion de CORS.")
    p(doc, "Le projet a été mené selon une démarche itérative conforme aux sept étapes demandées : caractérisation du besoin, spécification des exigences, choix architecturaux argumentés, implémentation, analyse de transférabilité, documentation et évaluation par des tests réels. Les résultats montrent un système fonctionnel et pertinent sur les scénarios testés, avec des limites identifiées (coût des appels API, dépendance à un modèle externe, gestion du contexte limitée à la session).")
    p(doc, "Mots-clés : chatbot, LLM, Gemini, FastAPI, React, entretiens d'embauche, CV, prompt engineering, déploiement cloud.")
    pagebreak(doc)

    # ---------- Abstract ----------
    h1(doc, "Abstract")
    p(doc, "This report presents the design, development, deployment and evaluation of JobCoach, an intelligent chatbot that helps candidates prepare for job interviews. The system analyses a CV against a job offer — as text or PDF, including scanned documents through Gemini's multimodal capabilities — then simulates an interactive interview in which an agent plays the role of a demanding recruiter. Each candidate answer is evaluated in real time on a scale of 1 to 5 with improvement axes, and a full report can be exported as PDF.")
    p(doc, "The architecture relies on a React (Vite) frontend and a FastAPI backend exposing a REST API consumed by the interface. All agentic logic is centralised in dedicated Python modules (prompts, text extraction, analysis, interview, evaluation) and relies on Google's Gemini API. Deployment uses a free shared hosting platform where the backend directly serves the static frontend build, providing a single URL with no CORS management.")
    p(doc, "The project followed an iterative approach aligned with the seven required steps: needs characterisation, requirements specification, argued architectural choices, implementation, transferability analysis, documentation and evaluation through real tests. Results show a functional and relevant system on the tested scenarios, with identified limitations (API call cost, dependence on an external model, context limited to the session).")
    p(doc, "Keywords: chatbot, LLM, Gemini, FastAPI, React, job interviews, CV, prompt engineering, cloud deployment.")
    pagebreak(doc)

    # ---------- Table des matières ----------
    h1(doc, "Table des matières")
    sommaire = [
        "Introduction générale",
        "Chapitre 1 — Contexte et analyse du besoin (Étape 1)",
        "    1.1. Contexte du projet",
        "    1.2. Analyse du besoin et du public cible",
        "    1.3. Traitement actuel du besoin",
        "    1.4. Cahier des charges initial",
        "Chapitre 2 — Exigences et décomposition fonctionnelle (Étape 2)",
        "    2.1. Exigences fonctionnelles",
        "    2.2. Exigences non fonctionnelles",
        "    2.3. Cas d'utilisation",
        "    2.4. Décomposition fonctionnelle et technique",
        "    2.5. Cas d'erreur et interactions",
        "Chapitre 3 — Architecture et décisions techniques (Étape 3)",
        "    3.1. Architecture générale",
        "    3.2. Choix du modèle de langage",
        "    3.3. Choix du framework backend",
        "    3.4. Choix du framework frontend",
        "    3.5. Absence de base de données",
        "    3.6. Stratégie de génération et gestion du contexte",
        "    3.7. Sécurité et gestion des erreurs",
        "Chapitre 4 — Réalisation et implémentation",
        "    4.1. Stack technologique retenue",
        "    4.2. Module d'extraction du CV (OCR)",
        "    4.3. Module d'analyse croisée",
        "    4.4. Module de simulation d'entretien",
        "    4.5. Module d'évaluation et de feedback",
        "    4.6. Export PDF",
        "    4.7. API REST et interface React",
        "    4.8. Gestion de version",
        "Chapitre 5 — Transférabilité et limites de généralisation (Étape 4)",
        "Chapitre 6 — Documentation et guide utilisateur (Étape 5)",
        "Chapitre 7 — Plan de tests, résultats et analyse des erreurs (Étape 6)",
        "Chapitre 8 — Stratégie et réalisation du déploiement",
        "Chapitre 9 — Bilan réflexif et perspectives (Étape 7)",
        "Conclusion générale",
        "Bibliographie et sitographie",
        "Annexes",
    ]
    for ligne in sommaire:
        doc.add_paragraph(ligne)
    pagebreak(doc)

    # ---------- Introduction générale ----------
    h1(doc, "Introduction générale")
    p(doc, "La recherche d'emploi constitue aujourd'hui une étape décisive et souvent anxiogène dans le parcours professionnel. Les candidats doivent non seulement présenter un curriculum vitae (CV) convaincant, mais aussi se préparer à affronter des entretiens oraux où chaque réponse est scrutée par un recruteur. Or, l'accès à des simulations d'entretien réalistes reste rare : les cabinets de coaching sont coûteux, les camarades disponibles pour s'entraîner sont difficiles à trouver, et les outils en ligne existants manquent généralement de personnalisation par rapport au poste visé.")
    p(doc, "Parallèlement, l'émergence des grands modèles de langage (LLM) — et en particulier de l'API Gemini de Google — ouvre la voie à des applications conversationnelles capables de comprendre, générer et évaluer du texte en français avec un niveau de qualité remarkable. Ces modèles permettent de concevoir des agents capables de jouer un rôle (ici, celui d'un recruteur), de suivre un contexte d'échange et de produire des retours constructifs.")
    p(doc, "C'est dans ce contexte que s'inscrit le projet JobCoach : un chatbot intelligent qui combine trois capacités complémentaires — l'analyse croisée d'un CV par rapport à une offre d'emploi, la simulation d'un entretien interactif mené par un agent jouant le rôle d'un recruteur, et l'évaluation en temps réel des réponses du candidat avec des axes d'amélioration. Le tout est intégré dans une plateforme web accessible depuis un navigateur, déployée en ligne et utilisable gratuitement.")
    p(doc, "Ce rapport rend compte de l'ensemble de la démarche suivie, conformément aux sept étapes exigées : caractérisation du problème, décomposition et organisation, structuration de la solution, généralisation et transfert, communication, évaluation et amélioration, et enfin réflexion métacognitive. Chaque décision technique est justifiée par des exigences, des contraintes ou des comparaisons d'options, et les résultats de tests réels sont présentés de manière transparente, y compris les erreurs rencontrées et les corrections apportées.")
    p(doc, "Le document est organisé en neuf chapitres. Le chapitre 1 analyse le besoin et établit le cahier des charges. Le chapitre 2 détaille les exigences fonctionnelles et non fonctionnelles ainsi que les cas d'utilisation. Le chapitre 3 présente l'architecture et argumente chaque choix technique. Le chapitre 4 décrit la réalisation concrète du système. Le chapitre 5 analyse la transférabilité et les limites de généralisation. Le chapitre 6 documente le système pour un autre ingénieur. Le chapitre 7 expose le plan de tests, les résultats et l'analyse des erreurs. Le chapitre 8 traite du déploiement. Enfin, le chapitre 9 conclut par un bilan réflexif et des perspectives d'évolution.")
    pagebreak(doc)

    # ================= CHAPITRE 1 =================
    h1(doc, "Chapitre 1 — Contexte et analyse du besoin (Étape 1)")

    h2(doc, "1.1. Contexte du projet")
    p(doc, "Le marché du travail connaît une transformation profonde : la multiplication des candidatures en ligne, la généralisation des entretiens vidéo et la forte concurrence entre candidats rendent la préparation aux entretiens plus stratégique que jamais. Un candidat moyen envoie des dizaines de candidatures mais ne peut pas s'entraîner auprès d'un professionnel pour chacune d'elles.")
    p(doc, "Dans ce contexte, les outils numériques d'aide à la recherche d'emploi se sont multipliés : générateurs de CV, plateformes de candidature, bases de questions d'entretien. Cependant, la plupart de ces outils souffrent de deux limites majeures : ils sont génériques (non adaptés à l'offre précise visée) et ils ne proposent pas de simulation interactive avec feedback personnalisé. Les solutions de coaching humain, elles, sont efficaces mais coûteuses et difficiles d'accès.")
    p(doc, "Par ailleurs, l'année universitaire 2026-2027 marque l'essor des interfaces conversationnelles grand public. Les modèles de langage de grande taille (LLM) exposés via API — tels que Gemini de Google — permettent désormais à un développeur de créer en quelques semaines des applications qui auraient nécessité des années de recherche il y a encore cinq ans. Ce projet vise précisément à exploiter cette opportunité dans un cas d'usage concret et mesurable.")

    h2(doc, "1.2. Analyse du besoin et du public cible")
    p(doc, "Le besoin identifié est le suivant : un utilisateur à la recherche d'un emploi souhaite (a) savoir si son CV correspond à une offre donnée, (b) identifier précisément ce qui lui manque, et (c) s'entraîner à l'entretien associé dans des conditions réalistes, avec un retour sur la qualité de ses réponses.")
    p(doc, "Le public cible est double :")
    puces(doc, [
        "Les candidats, étudiants ou jeunes diplômés, qui postulent pour la première fois ou qui préparent un changement de poste et ont besoin d'un entraînement accessible et peu coûteux.",
        "Les enseignants et formateurs, qui peuvent utiliser l'outil comme support pédagogique pour illustrer les techniques d'entretien et d'auto-évaluation.",
    ])
    p(doc, "Le contexte d'utilisation est celui d'une session de préparation individuelle, typiquement d'une durée de 15 à 30 minutes, sur un ordinateur avec connexion internet. L'utilisateur dispose de son CV (souvent au format PDF) et du texte d'une offre d'emploi qu'il a trouvée.")

    h2(doc, "1.3. Traitement actuel du besoin")
    p(doc, "Aujourd'hui, ce besoin est traité de trois façons principales, chacune avec ses limites :")
    numerote(doc, [
        "L'entraînement entre pairs : le candidat demande à un ami ou un camarade de jouer le recruteur. Limites : disponibilité aléatoire, absence de feedback structuré, questions non adaptées à l'offre.",
        "Le coaching professionnel : des cabinets spécialisés proposent des simulations réelles. Limites : coût élevé (souvent plusieurs centaines d'euros), accès restreint, nombre de sessions limité.",
        "Les ressources passives : livres, vidéos et sites listant des questions d'entretien classiques. Limites : pas d'interaction, pas de personnalisation par offre, pas d'évaluation des réponses.",
    ])
    p(doc, "Aucun de ces modes ne combine simultanément : personnalisation par rapport à une offre précise, interaction conversationnelle réaliste, évaluation automatique et feedback immédiat, et accessibilité gratuite. C'est précisément ce vide que JobCoach cherche à occuper.")

    h2(doc, "1.4. Cahier des charges initial")
    p(doc, "Le cahier des charges initial, rédigé à partir du sujet du projet, fixe les objectifs suivants :")
    puces(doc, [
        "Analyser un CV (PDF ou texte) par rapport à une offre d'emploi et produire : points forts, compétences manquantes, note de correspondance sur 100 et suggestions d'optimisation.",
        "Simuler un entretien en jeu de rôle : un agent joue le rôle d'un recruteur exigeant et pose des questions ciblées une par une, adaptées au poste.",
        "Évaluer chaque réponse du candidat sur une échelle de 1 à 5 et fournir un feedback constructif avec des axes d'amélioration.",
        "Offrir une interface web utilisable, avec gestion des erreurs et des interactions.",
        "Produire un déploiement accessible en ligne, avec instructions de test et remontée des problèmes.",
        "Rédiger un rapport d'ingénierie documentant exigences, décisions, tests et limites.",
    ])
    p(doc, "Les contraintes identifiées dès cette étape sont : la gratuité des services sous-jacents (budget étudiant nul), la simplicité de prise en main pour un utilisateur non technique, la gestion des documents PDF (y compris scannés), et la nécessité d'un déploiement accessible sans infrastructure dédiée.")

    # ================= CHAPITRE 2 =================
    h1(doc, "Chapitre 2 — Exigences et décomposition fonctionnelle (Étape 2)")

    h2(doc, "2.1. Exigences fonctionnelles")
    p(doc, "Les exigences fonctionnelles (RF) décomposent le besoin en fonctionnalités observables par l'utilisateur :")
    tableau(doc, "Tableau 2.1 — Exigences fonctionnelles",
        ["Réf.", "Exigence", "Priorité"],
        [
            ["RF1", "Importer un CV au format PDF ou saisir le texte brut du CV", "Haute"],
            ["RF2", "Saisir le texte d'une offre d'emploi", "Haute"],
            ["RF3", "Extraire le texte d'un CV PDF, y compris les PDF scannés (OCR)", "Haute"],
            ["RF4", "Produire une analyse croisée : points forts, compétences manquantes, note /100, suggestions d'optimisation", "Haute"],
            ["RF5", "Simuler un entretien : le recruteur pose des questions une par une, adaptées au poste", "Haute"],
            ["RF6", "Évaluer chaque réponse (note /5 + feedback + axes d'amélioration)", "Haute"],
            ["RF7", "Terminer l'entretien après un nombre défini d'échanges et produire un bilan", "Moyenne"],
            ["RF8", "Exporter l'analyse et le rapport d'entretien en PDF", "Moyenne"],
            ["RF9", "Gérer les erreurs (clé API absente, PDF illisible, réponse vide) avec des messages clairs", "Haute"],
            ["RF10", "Conserver le contexte entre les pages sans perte de données", "Haute"],
        ])

    h2(doc, "2.2. Exigences non fonctionnelles")
    p(doc, "Les exigences non fonctionnelles (RNF) concernent la qualité du service rendu :")
    tableau(doc, "Tableau 2.2 — Exigences non fonctionnelles",
        ["Réf.", "Exigence", "Critère mesurable"],
        [
            ["RNF1", "Temps de réponse acceptable", "Analyse complète en moins de 60 s ; question suivante en moins de 30 s"],
            ["RNF2", "Accessibilité", "Accessible via un navigateur web, sans installation"],
            ["RNF3", "Coût", "Fonctionnement sur des offres gratuites (API Gemini free tier, hébergement gratuit)"],
            ["RNF4", "Robustesse", "Aucun crash sur entrée invalide ; messages d'erreur explicites"],
            ["RNF5", "Sécurité", "Clé API jamais exposée côté client ; variables d'environnement côté serveur"],
            ["RNF6", "Maintenabilité", "Code modulaire, versionné sur Git, documenté"],
            ["RNF7", "Utilisabilité", "Interface en français, sans jargon technique, parcours guidé en 3 étapes"],
        ])

    h2(doc, "2.3. Cas d'utilisation")
    p(doc, "Les principaux cas d'utilisation identifiés sont les suivants :")
    numerote(doc, [
        "CU1 — Analyser son CV : l'utilisateur importe son PDF ou colle son texte, colle l'offre, lance l'analyse et consulte le résultat (note, forces, manques, suggestions).",
        "CU2 — S'entraîner à l'entretien : depuis le résultat de l'analyse, l'utilisateur démarre la simulation, lit la question du recruteur, tape sa réponse et reçoit note et feedback avant la question suivante.",
        "CU3 — Consulter le bilan : à la fin de l'entretien (nombre d'échanges atteint ou arrêt), l'utilisateur peut exporter le rapport complet en PDF.",
        "CU4 — Reprendre sa saisie : l'utilisateur peut revenir à l'étape 1 pour modifier le CV ou l'offre sans perdre le fil de sa session.",
        "CU5 — Gérer un incident : en cas d'erreur (fichier illisible, clé API, délai dépassé), l'utilisateur voit un message explicite et peut réessayer.",
    ])
    p(doc, "Acteurs : l'utilisateur (candidat), le système JobCoach (frontend + backend), l'API Gemini (service externe de génération), et implicitement le service d'hébergement (infrastructure).")

    h2(doc, "2.4. Décomposition fonctionnelle et technique")
    p(doc, "Le système se décompose en quatre sous-systèmes :")
    puces(doc, [
        "Sous-système de saisie : gestion du fichier CV (upload), du texte CV et du texte d'offre, avec validation des entrées.",
        "Sous-système agentique : extraction de texte PDF, analyse croisée CV/offre, conduite d'entretien, évaluation de réponses — entièrement basé sur des appels à Gemini avec des prompts spécialisés.",
        "Sous-système de restitution : affichage des résultats dans l'interface (cartes, listes, jauge, bulles de chat) et génération des PDF d'export.",
        "Sous-système de persistance de session : conservation en mémoire des données (CV, offre, analyse, historique d'entretien) le temps de la session utilisateur.",
    ])
    p(doc, "Côté technique, la décomposition suit une architecture client-serveur : le frontend React n'effectue aucune logique métier, il appelle l'API REST ; le backend FastAPI orchestre les modules agent ; les modules agent encapsulent chacun une responsabilité (extraction, analyse, entretien, évaluation, export PDF) et partagent un client Gemini configuré.")

    h2(doc, "2.5. Cas d'erreur et interactions")
    p(doc, "Les cas d'erreur anticipés et leur traitement prévu sont :")
    tableau(doc, "Tableau 2.3 — Cas d'erreur et gestion",
        ["Cas d'erreur", "Comportement attendu"],
        [
            ["Aucun fichier ni texte CV fourni", "Message : « Importe un CV (PDF ou TXT). »"],
            ["Offre vide", "Message : « Colle le texte de l'offre d'emploi. »"],
            ["PDF non extractible (scan)", "Bascule automatique vers l'OCR Gemini"],
            ["PDF illisible ou protégé", "Message d'erreur explicite, retour à la saisie"],
            ["Réponse vide dans l'entretien", "Bouton Envoyer désactivé tant que le champ est vide"],
            ["Clé API absente/invalide", "Erreur 500 avec message clair ; pas de crash de l'interface"],
            ["Délai API dépassé / coupure", "Message d'erreur, possibilité de réessayer"],
            ["Double clic sur un bouton", "État de chargement désactive le bouton pendant l'appel"],
        ])
    p(doc, "Les interactions entre la plateforme et le chatbot suivent un cycle strict : la plateforme envoie des données structurées (texte CV, offre, historique) ; le chatbot répond avec des sorties JSON contraintes par les prompts ; la plateforme valide puis affiche. Ce contrat est formalisé par les modèles Pydantic côté backend et les types de retour côté frontend.")
