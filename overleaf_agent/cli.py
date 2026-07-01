from __future__ import annotations

import argparse
from pathlib import Path

from overleaf_agent.llm import OpenAIResponsesLLM
from overleaf_agent.loop import OverleafAgent
from overleaf_agent.pdf import read_resume_input


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="overleaf-agent",
        description="Convert a Chinese resume into an English CV and Overleaf-ready LaTeX.",
    )
    parser.add_argument("--input", required=True, help="Path to a .pdf, .txt, or .md resume.")
    parser.add_argument(
        "--target",
        default="general internship or early-career applications",
        help="Target role, program, country, or application context.",
    )
    parser.add_argument(
        "--out",
        default="outputs",
        help="Directory where facts.json, cv_draft.md, resume.tex, and overleaf_steps.md are written.",
    )
    parser.add_argument(
        "--model",
        default=None,
        help="OpenAI model name. Defaults to OPENAI_MODEL or the package default.",
    )
    parser.add_argument(
        "--max-repair-attempts",
        type=int,
        default=1,
        help="Number of LLM repair attempts if local LaTeX validation fails.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    resume_text = read_resume_input(Path(args.input))
    llm = OpenAIResponsesLLM(model=args.model)
    agent = OverleafAgent(llm=llm, max_repair_attempts=args.max_repair_attempts)
    artifacts = agent.run(
        resume_text=resume_text,
        target=args.target,
        output_dir=Path(args.out),
    )

    print(f"Wrote facts: {artifacts.facts_path}")
    print(f"Wrote draft: {artifacts.draft_path}")
    print(f"Wrote LaTeX: {artifacts.latex_path}")
    print(f"Wrote Overleaf steps: {artifacts.steps_path}")
    if artifacts.latex_errors:
        print("LaTeX validation warnings:")
        for error in artifacts.latex_errors:
            print(f"- {error}")
        return 2
    return 0
