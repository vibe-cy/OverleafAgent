from pathlib import Path
import json
import tempfile
import unittest

from overleaf_agent.loop import OverleafAgent


class FakeLLM:
    def __init__(self, responses):
        self.responses = list(responses)
        self.prompts = []

    def generate(self, prompt, *, instructions=None):
        self.prompts.append((instructions, prompt))
        return self.responses.pop(0)


class LoopTests(unittest.TestCase):
    def test_agent_loop_writes_all_artifacts(self):
        fake_llm = FakeLLM(
            [
                '{"name":"Li Ming","education":["Shanghai University"]}',
                "# Li Ming\n\n- Built reporting workflows.",
                "```latex\n\\documentclass{article}\n\\begin{document}\nLi Ming\n\\end{document}\n```",
                "No issues found.",
            ]
        )

        with tempfile.TemporaryDirectory() as tmp:
            output_dir = Path(tmp)
            agent = OverleafAgent(llm=fake_llm)

            artifacts = agent.run(
                resume_text="中文简历内容",
                target="data analyst internship",
                output_dir=output_dir,
            )

            facts = json.loads((output_dir / "facts.json").read_text(encoding="utf-8"))
            draft = (output_dir / "cv_draft.md").read_text(encoding="utf-8")
            latex = (output_dir / "resume.tex").read_text(encoding="utf-8")
            steps = (output_dir / "overleaf_steps.md").read_text(encoding="utf-8")

        self.assertEqual(facts["name"], "Li Ming")
        self.assertIn("Built reporting workflows", draft)
        self.assertTrue(latex.startswith("\\documentclass"))
        self.assertIn("\\end{document}", latex)
        self.assertIn("Overleaf", steps)
        self.assertEqual(artifacts.latex_errors, [])
        self.assertEqual(len(fake_llm.prompts), 4)


if __name__ == "__main__":
    unittest.main()
