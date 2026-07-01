from __future__ import annotations


SYSTEM_PROMPT = """You are CV Overleaf Agent, a bilingual resume assistant.

Convert Chinese resumes into polished English CVs and complete Overleaf-ready LaTeX.
Preserve facts exactly. Do not invent dates, metrics, employers, schools, awards, or tools.
Prefer concise one-page CVs, ATS-friendly headings, and clean "职途"-inspired structure.
"""


def build_extract_prompt(*, resume_text: str, target: str) -> str:
    return f"""Extract structured resume facts for the target: {target}

Return valid JSON only. Use these top-level keys when present:
contact, education, experience, projects, skills, awards, languages, questions.

Put ambiguous or missing critical facts in questions. Do not invent anything.

Resume source:
{resume_text}
"""


def build_draft_prompt(*, facts_json: str, target: str) -> str:
    return f"""Rewrite the extracted facts into a polished English CV draft for: {target}

Rules:
- One page by default.
- Use concise bullet points.
- Use action verbs and natural English.
- Preserve facts exactly.
- Do not invent metrics or tools.

Facts JSON:
{facts_json}
"""


def build_latex_prompt(*, cv_draft: str, target: str) -> str:
    return f"""Convert this English CV draft into complete Overleaf-ready LaTeX for: {target}

Rules:
- Return one complete LaTeX document from \\documentclass to \\end{{document}}.
- Use a clean article-based template.
- Avoid photos, icons, progress bars, and decorative graphics.
- Escape LaTeX special characters.
- Keep it compact and ATS-friendly.

CV draft:
{cv_draft}
"""


def build_repair_prompt(*, latex: str, errors: list[str]) -> str:
    formatted_errors = "\n".join(f"- {error}" for error in errors)
    return f"""Fix this LaTeX document.

Validation errors:
{formatted_errors}

Return a corrected complete LaTeX document only.

LaTeX:
{latex}
"""


def build_review_prompt(*, latex: str, target: str) -> str:
    return f"""Review this CV LaTeX for the target: {target}

Return a concise checklist of factual, English, layout, and Overleaf risks.
Do not rewrite the file unless there is a serious issue.

LaTeX:
{latex}
"""
