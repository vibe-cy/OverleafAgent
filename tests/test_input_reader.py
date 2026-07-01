from pathlib import Path
import tempfile
import unittest

from overleaf_agent.pdf import read_resume_input


class InputReaderTests(unittest.TestCase):
    def test_read_resume_input_reads_text_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "resume.md"
            path.write_text("中文简历内容", encoding="utf-8")

            result = read_resume_input(path)

        self.assertEqual(result, "中文简历内容")


if __name__ == "__main__":
    unittest.main()
