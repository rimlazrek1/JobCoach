import io

from pypdf import PdfReader


def extraire_texte_cv(fichier) -> str:
    """Extrait le texte d'un CV. Accepte un chemin de fichier, un UploadedFile
    Streamlit (.pdf ou .txt)."""
    nom = getattr(fichier, "name", None) or str(fichier)

    if nom.lower().endswith(".txt"):
        data = fichier if isinstance(fichier, (bytes, str)) else fichier.read()
        if isinstance(data, bytes):
            return data.decode("utf-8", errors="replace").strip()
        with open(fichier, "r", encoding="utf-8", errors="replace") as f:
            return f.read().strip()

    try:
        if hasattr(fichier, "read"):
            source = io.BytesIO(fichier.read())
        else:
            source = fichier
        reader = PdfReader(source)
        texte = [(page.extract_text() or "") for page in reader.pages]
    except Exception as exc:
        raise RuntimeError(f"Impossible de lire le PDF: {exc}") from exc

    contenu = "\n".join(texte).strip()
    if not contenu:
        raise RuntimeError(
            "PDF vide ou scanne (image). La reconnaissance de texte (OCR) n'est pas "
            "supportee dans cette version. Fournis un PDF contenant du texte selectionnable."
        )
    return contenu
