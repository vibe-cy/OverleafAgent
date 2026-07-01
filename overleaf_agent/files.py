from __future__ import annotations

from pathlib import Path


OVERLEAF_STEPS = """# Overleaf Steps

1. Open Overleaf.
2. Select New Project.
3. Choose Blank Project.
4. Delete the default starter code in `main.tex`.
5. Paste the contents of `resume.tex`.
6. Click Recompile.
7. Review the PDF and adjust facts, spacing, or bullets if needed.
"""


def ensure_output_dir(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def write_text(path: Path, content: str) -> Path:
    path.write_text(content.rstrip() + "\n", encoding="utf-8")
    return path
