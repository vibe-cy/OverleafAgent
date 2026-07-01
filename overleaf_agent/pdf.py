from __future__ import annotations

from pathlib import Path


class InputReadError(RuntimeError):
    pass


def read_resume_input(path: Path) -> str:
    if not path.exists():
        raise InputReadError(f"Input file does not exist: {path}")

    suffix = path.suffix.lower()
    if suffix in {".txt", ".md"}:
        return path.read_text(encoding="utf-8").strip()
    if suffix == ".pdf":
        return _read_pdf(path).strip()
    raise InputReadError("Unsupported input type. Use .pdf, .txt, or .md.")


def _read_pdf(path: Path) -> str:
    reader_class = _load_pdf_reader()
    try:
        reader = reader_class(str(path))
        pages = getattr(reader, "pages", [])
        text = "\n".join(page.extract_text() or "" for page in pages)
    except Exception as exc:
        raise InputReadError(f"Could not extract text from PDF: {path}") from exc
    if not text.strip():
        raise InputReadError("No extractable text found in the PDF. Try exporting the resume as text.")
    return text


def _load_pdf_reader():
    try:
        from pypdf import PdfReader

        return PdfReader
    except ImportError:
        try:
            from PyPDF2 import PdfReader

            return PdfReader
        except ImportError as exc:
            raise InputReadError(
                "PDF input requires `pypdf` or `PyPDF2`. Install one with `pip install pypdf`."
            ) from exc
