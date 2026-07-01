# CV Overleaf Agent Design

## Goal

Create a public GitHub template repository for an agent that turns Chinese resume PDFs or text resumes into polished English CVs and Overleaf-ready LaTeX.

## Audience

The primary audience is Chinese-speaking students, new graduates, and early-career candidates who want an English CV but do not want to manually learn LaTeX or resume translation conventions.

## Architecture

The repository is a documentation-first template package. It contains reusable agent instructions, copyable user prompts, a clean LaTeX resume template, example input/output, and Overleaf troubleshooting docs. There is no runtime app, build system, or external dependency.

## Components

- `README.md`: public entry point and quick-start tutorial.
- `agent/custom-gpt-instructions.md`: Custom GPT Builder instructions.
- `agent/system-prompt.md`: portable prompt for other agent frameworks.
- `agent/user-prompts.md`: prompt sequence for users.
- `templates/resume.tex`: clean one-page Overleaf template.
- `templates/resume-cn-to-en-notes.md`: translation and style rules.
- `examples/input-brief.md`: fictional example source.
- `examples/output-latex.tex`: fictional example generated output.
- `docs/overleaf-workflow.md`: Overleaf usage and error handling.
- `docs/quality-checklist.md`: final review checklist.

## Behavior

The agent should extract source resume facts, ask only for critical missing details, generate a polished English CV, then generate complete LaTeX. It must not invent facts, metrics, school names, company names, dates, awards, or technologies.

## Validation

Validation checks are file-oriented:

- Confirm required files exist.
- Confirm there are no unresolved placeholder markers.
- Confirm LaTeX examples contain complete `\documentclass` and `\end{document}` markers.
- Confirm git has a clean staged commit before pushing.
