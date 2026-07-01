from __future__ import annotations

import re


LATEX_ESCAPES = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}


def escape_latex_text(text: str) -> str:
    return "".join(LATEX_ESCAPES.get(character, character) for character in text)


def clean_latex_response(response: str) -> str:
    fenced = re.search(r"```(?:latex|tex)?\s*(.*?)```", response, flags=re.DOTALL | re.IGNORECASE)
    if fenced:
        return fenced.group(1).strip()
    return response.strip()


def validate_latex_document(latex: str) -> list[str]:
    errors: list[str] = []
    if "\\documentclass" not in latex:
        errors.append("Missing \\\\documentclass.")
    if "\\begin{document}" not in latex:
        errors.append("Missing \\\\begin{document}.")
    if "\\end{document}" not in latex:
        errors.append("Missing \\\\end{document}.")
    if "\\begin{document}" in latex and "\\end{document}" in latex and latex.count("\\begin{document}") != latex.count("\\end{document}"):
        errors.append("Mismatched document begin/end markers.")
    return errors
