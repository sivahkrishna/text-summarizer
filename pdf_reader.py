import re
from pypdf import PdfReader


def extract_text_from_pdf(source) -> str:
    """Read all pages of a PDF (file path or uploaded file) and return clean text."""
    reader = PdfReader(source)
    pages = [page.extract_text() or "" for page in reader.pages]
    text = "\n".join(pages)

    if not text.strip():
        raise ValueError("No text found. The PDF may be scanned (image-based).")

    text = re.sub(r"-\n", "", text)   # fix words split across lines
    return text