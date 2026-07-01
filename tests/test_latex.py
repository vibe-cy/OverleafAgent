import unittest

from overleaf_agent.latex import (
    clean_latex_response,
    escape_latex_text,
    validate_latex_document,
)


class LatexTests(unittest.TestCase):
    def test_escape_latex_text_escapes_common_special_characters(self):
        text = "A&B_50% #1 costs $5"

        escaped = escape_latex_text(text)

        self.assertEqual(escaped, r"A\&B\_50\% \#1 costs \$5")

    def test_clean_latex_response_extracts_fenced_latex(self):
        response = "Here is the file:\n```latex\n\\documentclass{article}\n\\begin{document}\nHi\n\\end{document}\n```"

        cleaned = clean_latex_response(response)

        self.assertEqual(
            cleaned,
            "\\documentclass{article}\n\\begin{document}\nHi\n\\end{document}",
        )

    def test_validate_latex_document_reports_missing_document_end(self):
        errors = validate_latex_document("\\documentclass{article}\n\\begin{document}\nHi")

        self.assertEqual(errors, ["Missing \\\\end{document}."])


if __name__ == "__main__":
    unittest.main()
