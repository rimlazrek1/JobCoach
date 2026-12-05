import io

from pypdf import PdfReader

from .config import GEMINI_MODEL, get_client


def _extraire_texte_pdf_vision(pdf_bytes: bytes) -> str:
    """Fallback pour les PDF scannes : Gemini lit le document comme une image."""
    from google.genai import types

    client = get_client()
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=[
            types.Part.from_bytes(data=pdf_bytes, mime_type="application/pdf"),
            "Extrais integralelement le texte de ce document (un CV). "
            "Retourne uniquement le texte brut, sans commentaire ni formatage.",
        ],
    )
    return response.text.strip()


def extraire_texte_cv(fichier) -> str:
    """Extrait le texte d'un CV. Accepte un chemin de fichier, un UploadedFile
    Streamlit (.pdf ou .txt)."""
    nom = (
        getattr(fichier, "name", None)
        or getattr(fichier, "filename", None)
        or str(fichier)
    )

    if nom.lower().endswith(".txt"):
        data = fichier if isinstance(fichier, (bytes, str)) else fichier.read()
        if isinstance(data, bytes):
            return data.decode("utf-8", errors="replace").strip()
        with open(fichier, "r", encoding="utf-8", errors="replace") as f:
            return f.read().strip()

    pdf_bytes = None
    try:
        if hasattr(fichier, "read"):
            pdf_bytes = fichier.read()
            source = io.BytesIO(pdf_bytes)
        else:
            with open(fichier, "rb") as f:
                pdf_bytes = f.read()
            source = io.BytesIO(pdf_bytes)
        reader = PdfReader(source)
        texte = [(page.extract_text() or "") for page in reader.pages]
        contenu = "\n".join(texte).strip()
    except Exception as exc:
        raise RuntimeError(f"Impossible de lire le PDF: {exc}") from exc

    if contenu:
        return contenu

    # PDF scanne (image) : on delegue la lecture a Gemini
    try:
        contenu = _extraire_texte_pdf_vision(pdf_bytes)
    except Exception as exc:
        raise RuntimeError(
            f"PDF scanne detecte, mais la lecture automatique a echoue: {exc}"
        ) from exc

    if not contenu:
        raise RuntimeError("Impossible d'extraire du texte de ce PDF.")
    return contenu
