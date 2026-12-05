const API = (import.meta.env.VITE_API_URL ?? "") + "/api";

async function post(url, body, isForm = false) {
  const res = await fetch(API + url, {
    method: "POST",
    body: isForm ? body : JSON.stringify(body),
    headers: isForm ? {} : { "Content-Type": "application/json" },
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || `Erreur ${res.status}`);
  }
  return res.json();
}

export function analyzeFile(file, offre) {
  const fd = new FormData();
  fd.append("fichier", file);
  fd.append("offre", offre);
  return post("/analyze-file", fd, true);
}

export function startInterview(cvTexte, offre) {
  return post("/interview/start", { cv_texte: cvTexte, offre_texte: offre });
}

export function nextQuestion(historique, offre) {
  return post("/interview/next", { historique, offre_texte: offre });
}

export function evaluate(question, reponse, contexte) {
  return post("/evaluate", { question, reponse, contexte });
}

export async function downloadPdf(url, body, filename) {
  const res = await fetch(API + url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) throw new Error(`Erreur ${res.status}`);
  const blob = await res.blob();
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = filename;
  a.click();
  URL.revokeObjectURL(a.href);
}
