# Projet : "JobCoach" — L'Agent Simulateur d'Entretien et Optimiseur de CV

Un agent intelligent qui aide un candidat à se préparer pour un entretien d'embauche en analysant son CV par rapport à une offre d'emploi, puis en simulant un vrai entretien interactif adapté au poste.

#### 🎯 Ce que l'agent fait concrètement

1. **Analyse croisée :** L'utilisateur importe son CV (en PDF ou texte) et colle le texte d'une offre d'emploi. L'agent détecte les points forts, les compétences manquantes et donne une note de correspondance (matching).
2. **Simulation d'entretien (Jeu de rôle) :** L'agent se met dans la peau d'un recruteur exigent (technique ou RH) et pose des questions ciblées une par une.
3. **Feedback en direct :** À chaque réponse de l'utilisateur, l'agent analyse la qualité de la réponse, donne des axes d'amélioration et passe à la question suivante.

### 🛠️ Les "Outils" (Tools) à coder en Python

Pour que ce soit un vrai agent, donnez-lui 2 fonctions principales :

1. **`extraire_texte_cv(chemin_pdf)`** : Lit le fichier PDF du CV pour en extraire le contenu brut.
2. **`evaluer_reponse_candidat(question, reponse, contexte_poste)`** : Analyse la réponse de l'utilisateur sur une échelle de 1 à 5 et génère un feedback constructif.

### ⚙️ Stack Technique (Simple & Rapide)

- **Backend / Logique Agent :** Python + API Gemini (avec un prompt système strict pour le rôle de recruteur).
- **Extraction de documents :** `pypdf` ou `pdfplumber` pour lire le CV.
- **Interface :** `Streamlit` (idéal pour avoir un espace de chat d'un côté et un panneau de feedback/score de l'autre).