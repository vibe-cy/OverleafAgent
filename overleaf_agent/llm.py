from __future__ import annotations

import os
from typing import Any, Optional, Protocol


DEFAULT_MODEL = "gpt-5.4"


class LLM(Protocol):
    def generate(self, prompt: str, *, instructions: Optional[str] = None) -> str:
        """Generate text for a prompt."""


class OpenAIResponsesLLM:
    def __init__(self, model: Optional[str] = None) -> None:
        self.model = model or os.getenv("OPENAI_MODEL", DEFAULT_MODEL)

    def generate(self, prompt: str, *, instructions: Optional[str] = None) -> str:
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError(
                "The openai package is required for live agent runs. Install it with `pip install openai`."
            ) from exc

        client = OpenAI()
        response = client.responses.create(
            model=self.model,
            instructions=instructions,
            input=prompt,
        )
        output_text = getattr(response, "output_text", None)
        if output_text:
            return str(output_text)
        return _extract_response_text(response)


def _extract_response_text(response: Any) -> str:
    chunks: list[str] = []
    for output in getattr(response, "output", []) or []:
        for item in getattr(output, "content", []) or []:
            text = getattr(item, "text", None)
            if text:
                chunks.append(str(text))
    if chunks:
        return "\n".join(chunks)
    return str(response)
