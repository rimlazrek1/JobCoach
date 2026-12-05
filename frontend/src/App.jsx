import { useEffect, useRef, useState } from "react";
import "./App.css";
import {
  analyzeFile,
  downloadPdf,
  evaluate,
  nextQuestion,
  startInterview,
} from "./api";

const OBJECTIF_ECHANGES = 8;

function badgeNote(note, max = 5) {
  const pct = Math.max(0, Math.min(100, (note / max) * 100));
  const color = pct >= 70 ? "var(--ok)" : pct >= 45 ? "var(--warn)" : "var(--bad)";
  return (
    <span className="note-badge" style={{ background: color }}>
      {note}/{max}
    </span>
  );
}

function liste(items) {
  if (!items || items.length === 0) return <em className="muted">Aucun.</em>;
  return (
    <ul className="plain">
      {items.map((x, i) => (
        <li key={i}>{x}</li>
      ))}
    </ul>
  );
}

export default function App() {
  const [page, setPage] = useState("saisie"); // saisie | resultat | entretien
  const [fichier, setFichier] = useState(null);
  const [offre, setOffre] = useState("");
  const [cvTexte, setCvTexte] = useState("");
  const [cvNom, setCvNom] = useState("");
  const [analyse, setAnalyse] = useState(null);
  const [question, setQuestion] = useState("");
  const [historique, setHistorique] = useState([]);
  const [termine, setTermine] = useState(false);
  const [reponse, setReponse] = useState("");
  const [chargement, setChargement] = useState("");
  const [erreur, setErreur] = useState("");
  const chatRef = useRef(null);

  useEffect(() => {
    chatRef.current?.scrollIntoView({ behavior: "smooth", block: "end" });
  }, [historique, question]);

  async function lancerAnalyse() {
    setErreur("");
    if (!offre.trim()) return setErreur("Colle le texte de l'offre d'emploi.");
    if (!fichier && !cvTexte) return setErreur("Importe un CV (PDF ou TXT).");
    setChargement("Analyse en cours...");
    try {
      let data;
      if (fichier) {
        data = await analyzeFile(fichier, offre);
        setCvTexte(data.cv_texte);
        setCvNom(fichier.name);
      } else {
        const res = await fetch("/api/analyze", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ cv_texte: cvTexte, offre_texte: offre }),
        });
        const a = await res.json();
        if (!res.ok) throw new Error(a.detail || "Erreur");
        data = { analyse: a };
      }
      setAnalyse(data.analyse);
      setPage("resultat");
    } catch (e) {
      setErreur(e.message);
    } finally {
      setChargement("");
    }
  }

  async function demarrerEntretien() {
    setErreur("");
    setChargement("Préparation de l'entretien...");
    try {
      const data = await startInterview(cvTexte, offre);
      setQuestion(data.question);
      setHistorique([]);
      setTermine(false);
      setPage("entretien");
    } catch (e) {
      setErreur(e.message);
    } finally {
      setChargement("");
    }
  }

  async function envoyerReponse() {
    const texte = reponse.trim();
    if (!texte || !question) return;
    setErreur("");
    setChargement("Évaluation...");
    try {
      const feedback = await evaluate(question, texte, offre);
      const nouvelHistorique = [
        ...historique,
        { question, reponse: texte, feedback },
      ];
      setHistorique(nouvelHistorique);
      setReponse("");
      const suivant = await nextQuestion(nouvelHistorique, offre);
      if (suivant.termine || !suivant.question) {
        setTermine(true);
        setQuestion("");
      } else {
        setQuestion(suivant.question);
      }
    } catch (e) {
      setErreur(e.message);
    } finally {
      setChargement("");
    }
  }

  function relancer() {
    setErreur("");
    setChargement("Préparation de l'entretien...");
    startInterview(cvTexte, offre)
      .then((data) => {
        setQuestion(data.question);
        setHistorique([]);
        setTermine(false);
      })
      .catch((e) => setErreur(e.message))
      .finally(() => setChargement(""));
  }

  return (
    <div className="app">
      <div className="hero">
        <h1>JobCoach</h1>
        <p>
          Simulateur d'entretien et optimiseur de CV. Analyse ton CV face à une
          offre, puis entraîne-toi avec un recruteur virtuel.
        </p>
      </div>

      {erreur && <div className="alert alert-error">{erreur}</div>}
      {chargement && <div className="alert alert-info">{chargement}</div>}

      {page === "saisie" && (
        <>
          <span className="step-tag">ÉTAPE 1 / 2</span>
          <h2>Analyser ton CV</h2>
          <p className="muted">
            Importe ton CV et colle le texte de l'offre d'emploi. L'agent
            calculera ton score de correspondance, tes points forts et les
            compétences manquantes.
          </p>
          <div className="card-box">
            {cvTexte && (
              <div className="alert alert-info">
                CV déjà chargé : <strong>{cvNom || "fichier précédent"}</strong>.
                Tu peux en importer un autre pour le remplacer.
              </div>
            )}
            <label>CV (PDF ou TXT)</label>
            <input
              type="file"
              accept=".pdf,.txt"
              onChange={(e) => setFichier(e.target.files[0] || null)}
            />
            <label>Texte de l'offre d'emploi</label>
            <textarea
              rows={7}
              placeholder="Colle ici le texte complet de l'offre..."
              value={offre}
              onChange={(e) => setOffre(e.target.value)}
            />
            <div className="btn-row">
              <button className="btn btn-primary" onClick={lancerAnalyse}>
                Analyser
              </button>
            </div>
          </div>
          {analyse && (
            <button
              className="btn"
              onClick={() => {
                setPage("resultat");
              }}
            >
              Voir le résultat de l'analyse →
            </button>
          )}
        </>
      )}

      {page === "resultat" && analyse && (
        <>
          <span className="step-tag">ÉTAPE 1 / 2</span>
          <h2>Résultat de l'analyse</h2>
          <p>
            <strong>Note de correspondance :</strong>{" "}
            {badgeNote(analyse.note_matching, 100)}
          </p>
          <div className="score-bar">
            <div
              className="score-fill"
              style={{ width: `${analyse.note_matching}%` }}
            />
          </div>
          {analyse.justification && (
            <p className="muted">Justification : {analyse.justification}</p>
          )}
          <div className="columns">
            <div>
              <strong>Points forts</strong>
              {liste(analyse.forces)}
            </div>
            <div>
              <strong>Compétences manquantes</strong>
              {liste(analyse.competences_manquantes)}
            </div>
          </div>
          {analyse.suggestions_optimisation?.length > 0 && (
            <div style={{ marginTop: "1rem" }}>
              <strong>Suggestions d'optimisation du CV</strong>
              {liste(analyse.suggestions_optimisation)}
            </div>
          )}
          <div className="btn-row">
            <button
              className="btn"
              onClick={() =>
                downloadPdf(
                  "/export/analyse",
                  { analyse },
                  "jobcoach_analyse.pdf"
                ).catch((e) => setErreur(e.message))
              }
            >
              Exporter l'analyse (PDF)
            </button>
            <button className="btn btn-primary" onClick={demarrerEntretien}>
              Démarrer la simulation d'entretien
            </button>
            <button className="btn" onClick={() => setPage("saisie")}>
              ← Modifier le CV / l'offre
            </button>
          </div>
        </>
      )}

      {page === "entretien" && (
        <>
          <span className="step-tag">ÉTAPE 2 / 2</span>
          <div
            style={{
              display: "flex",
              justifyContent: "space-between",
              alignItems: "center",
            }}
          >
            <h2 style={{ margin: 0 }}>Simulation d'entretien</h2>
            <div style={{ display: "flex", gap: ".6rem" }}>
              {historique.length > 0 && (
                <button
                  className="btn"
                  onClick={() =>
                    downloadPdf(
                      "/export/entretien",
                      { historique, offre_texte: offre },
                      "jobcoach_entretien.pdf"
                    ).catch((e) => setErreur(e.message))
                  }
                >
                  Exporter (PDF)
                </button>
              )}
              <button
                className="btn"
                onClick={() => {
                  setPage("resultat");
                }}
              >
                Quitter l'entretien
              </button>
            </div>
          </div>

          <details className="expander" style={{ marginTop: "1rem" }}>
            <summary>Voir le résultat de l'analyse</summary>
            <p>
              <strong>Note de correspondance :</strong>{" "}
              {analyse?.note_matching}/100
            </p>
            {analyse?.justification && (
              <p className="muted">
                Justification : {analyse.justification}
              </p>
            )}
            <strong>Points forts</strong>
            {liste(analyse?.forces)}
            <strong>Compétences manquantes</strong>
            {liste(analyse?.competences_manquantes)}
            {analyse?.suggestions_optimisation?.length > 0 && (
              <>
                <strong>Suggestions d'optimisation du CV</strong>
                {liste(analyse.suggestions_optimisation)}
              </>
            )}
          </details>

          <div ref={chatRef} />
          {historique.map((e, i) => (
            <div key={i}>
              <div className="bubble bubble-rec">
                <div className="who">Recruteur</div>
                {e.question}
              </div>
              <div className="bubble bubble-cand">
                <div className="who">Toi</div>
                {e.reponse}
              </div>
              {e.feedback && (
                <div className="fb-inline">
                  <div className="fb-head">
                    <strong>Feedback sur ta réponse</strong>
                    {badgeNote(e.feedback.note)}
                  </div>
                  <p style={{ margin: ".2rem 0" }}>{e.feedback.feedback}</p>
                  <strong>Axes d'amélioration</strong>
                  {liste(e.feedback.axes_amelioration)}
                </div>
              )}
            </div>
          ))}

          {question && !termine && (
            <>
              <div className="bubble bubble-rec">
                <div className="who">Recruteur</div>
                {question}
              </div>
              <div className="chat-input-row">
                <input
                  placeholder="Ta réponse..."
                  value={reponse}
                  onChange={(e) => setReponse(e.target.value)}
                  onKeyDown={(e) => e.key === "Enter" && envoyerReponse()}
                />
                <button
                  className="btn btn-primary"
                  onClick={envoyerReponse}
                  disabled={!reponse.trim() || !!chargement}
                >
                  Envoyer
                </button>
              </div>
            </>
          )}

          {termine && (
            <div className="alert alert-success">
              Entretien terminé. Tu peux relancer une simulation.
              <div className="btn-row">
                <button className="btn btn-primary" onClick={relancer}>
                  Relancer l'entretien
                </button>
              </div>
            </div>
          )}

          {(historique.length > 0 || question) && (
            <div className="progress-wrap">
              <div className="progress-track">
                <div
                  className="progress-fill-bar"
                  style={{
                    width: `${
                      termine
                        ? 100
                        : Math.min(
                            (historique.length / OBJECTIF_ECHANGES) * 100,
                            100
                          )
                    }%`,
                  }}
                />
              </div>
              <div className="progress-label">
                {termine
                  ? `Entretien terminé — ${historique.length} échange${historique.length > 1 ? "s" : ""}`
                  : `Échange ${Math.min(historique.length, OBJECTIF_ECHANGES)} / ${OBJECTIF_ECHANGES}`}
              </div>
            </div>
          )}
        </>
      )}
    </div>
  );
}
