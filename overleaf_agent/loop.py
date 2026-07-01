from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from overleaf_agent.files import OVERLEAF_STEPS, ensure_output_dir, write_text
from overleaf_agent.latex import clean_latex_response, validate_latex_document
from overleaf_agent.llm import LLM
from overleaf_agent.prompts import (
    SYSTEM_PROMPT,
    build_draft_prompt,
    build_extract_prompt,
    build_latex_prompt,
    build_review_prompt,
    build_repair_prompt,
)


@dataclass(frozen=True)
class AgentArtifacts:
    facts_path: Path
    draft_path: Path
    latex_path: Path
    steps_path: Path
    latex_errors: list[str]


class OverleafAgent:
    def __init__(self, llm: LLM, max_repair_attempts: int = 1) -> None:
        self.llm = llm
        self.max_repair_attempts = max(0, max_repair_attempts)

    def run(self, *, resume_text: str, target: str, output_dir: Path) -> AgentArtifacts:
        output_dir = ensure_output_dir(output_dir)

        facts_response = self.llm.generate(
            build_extract_prompt(resume_text=resume_text, target=target),
            instructions=SYSTEM_PROMPT,
        )
        facts_json = _normalize_json(facts_response)

        draft = self.llm.generate(
            build_draft_prompt(facts_json=facts_json, target=target),
            instructions=SYSTEM_PROMPT,
        ).strip()

        latex = clean_latex_response(
            self.llm.generate(
                build_latex_prompt(cv_draft=draft, target=target),
                instructions=SYSTEM_PROMPT,
            )
        )
        latex_errors = validate_latex_document(latex)

        for _ in range(self.max_repair_attempts):
            if not latex_errors:
                break
            latex = clean_latex_response(
                self.llm.generate(
                    build_repair_prompt(latex=latex, errors=latex_errors),
                    instructions=SYSTEM_PROMPT,
                )
            )
            latex_errors = validate_latex_document(latex)

        review = self.llm.generate(
            build_review_prompt(latex=latex, target=target),
            instructions=SYSTEM_PROMPT,
        ).strip()

        facts_path = write_text(output_dir / "facts.json", facts_json)
        draft_path = write_text(output_dir / "cv_draft.md", draft)
        latex_path = write_text(output_dir / "resume.tex", latex)
        steps_path = write_text(output_dir / "overleaf_steps.md", OVERLEAF_STEPS + "\n## Agent Review\n\n" + review)

        return AgentArtifacts(
            facts_path=facts_path,
            draft_path=draft_path,
            latex_path=latex_path,
            steps_path=steps_path,
            latex_errors=latex_errors,
        )


def _normalize_json(text: str) -> str:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        cleaned = cleaned.removeprefix("json").strip()
    try:
        parsed = json.loads(cleaned)
    except json.JSONDecodeError:
        parsed = {"raw": cleaned}
    return json.dumps(parsed, ensure_ascii=False, indent=2)
