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


def _lire_source(fichier) -> bytes:
    """Retourne les bytes du fichier (chemin, bytes, UploadedFile sync/async)."""
    import asyncio
    import inspect

    if isinstance(fichier, bytes):
        return fichier
    if isinstance(fichier, str):
        with open(fichier, "rb") as f:
            return f.read()
    data = fichier.read()
    if inspect.isawaitable(data):
        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            loop = None
        if loop and loop.is_running():
            # ne devrait pas arriver : l'appelant async doit await read()
            raise RuntimeError(
                "UploadFile async detecte : utilise await fichier.read()"
            )
        data = asyncio.run(data)
    return data


def extraire_texte_cv(fichier, nom_fichier: str | None = None) -> str:
    """Extrait le texte d'un CV. Accepte un chemin, des bytes, ou un fichier
    upload (.pdf ou .txt)."""
    nom = (
        nom_fichier
        or getattr(fichier, "name", None)
        or getattr(fichier, "filename", None)
        or str(fichier)
    )

    raw = _lire_source(fichier)

    if nom.lower().endswith(".txt"):
        return raw.decode("utf-8", errors="replace").strip()

    try:
        reader = PdfReader(io.BytesIO(raw))
        texte = [(page.extract_text() or "") for page in reader.pages]
        contenu = "\n".join(texte).strip()
    except Exception as exc:
        raise RuntimeError(f"Impossible de lire le PDF: {exc}") from exc

    if contenu:
        return contenu

    # PDF scanne (image) : on delegue la lecture a Gemini
    try:
        contenu = _extraire_texte_pdf_vision(raw)
    except Exception as exc:
        raise RuntimeError(
            f"PDF scanne detecte, mais la lecture automatique a echoue: {exc}"
        ) from exc

    if not contenu:
        raise RuntimeError("Impossible d'extraire du texte de ce PDF.")
    return contenu
