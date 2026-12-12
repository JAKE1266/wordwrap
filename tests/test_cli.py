"""CLI 端到端测试(英文/中文/混合/JSON/错误路径)。"""

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

from pathlib import Path

from wordwrap._vendor.cjktable import width as display_width
from wordwrap.cli import main


class CliTest(unittest.TestCase):
    def run_cli(self, *args, stdin=""):
        backup = sys.stdin
        stdout, stderr = io.StringIO(), io.StringIO()
        sys.stdin = io.StringIO(stdin)
        try:
            with contextlib.redirect_stdout(stdout), \
                    contextlib.redirect_stderr(stderr):
                code = main(list(args))
        finally:
            sys.stdin = backup
        return code, stdout.getvalue(), stderr.getvalue()

    def test_english_wrap(self):
        code, out, err = self.run_cli("--columns", "10", stdin="hello brave new world")
        self.assertEqual(code, 0, err)
        lines = out.splitlines()
        self.assertTrue(all(len(line) <= 10 for line in lines))
        self.assertIn("hello", out)

    def test_cjk_wraps_by_display_width(self):
        code, out, _ = self.run_cli("--columns", "8", stdin="中文内容很长需要换行")
        self.assertEqual(code, 0)
        for line in out.splitlines():
            self.assertLessEqual(display_width(line), 8)

    def test_mixed_text(self):
        code, out, _ = self.run_cli("--columns", "12", stdin="abc中文def继续")
        self.assertEqual(code, 0)
        self.assertTrue(all(display_width(l) <= 12 for l in out.splitlines()))

    def test_explicit_newline_preserved(self):
        code, out, _ = self.run_cli("--columns", "20", stdin="第一行\n第二行")
        self.assertEqual(out, "第一行\n第二行\n")

    def test_json_output(self):
        code, out, _ = self.run_cli("--columns", "10", "--json", stdin="a b c")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(data["columns"], 10)
        self.assertEqual(data["count"], len(data["lines"]))
        self.assertEqual("".join(data["lines"]).replace(" ", ""), "abc")

    def test_file_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "text.txt"
            path.write_text("hello world", encoding="utf-8")
            code, out, _ = self.run_cli(str(path), "--columns", "5")
        self.assertEqual(code, 0)
        self.assertTrue(all(len(l) <= 5 for l in out.splitlines()))

    def test_missing_file(self):
        code, _, err = self.run_cli("ghost.txt")
        self.assertEqual(code, 1)
        self.assertIn("文件不存在", err)

    def test_empty_stdin(self):
        code, _, err = self.run_cli()
        self.assertEqual(code, 1)
        self.assertIn("没有内容", err)

    def test_columns_guard(self):
        code, _, err = self.run_cli("--columns", "0", stdin="x")
        self.assertEqual(code, 1)
        self.assertIn("至少为 1", err)


class ConsoleEncodingTest(unittest.TestCase):
    def test_chinese_output_under_cp1252_console(self):
        """英文 Windows(cp1252)控制台下,中文按 UTF-8 输出且不崩溃。"""
        env = {**os.environ, "PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0",
               "PYTHONPATH": str(Path(__file__).resolve().parents[1] / "src")}

        result = subprocess.run(
            [sys.executable, "-m", "wordwrap", "--columns", "0"],
            capture_output=True, env=env)
        self.assertEqual(result.returncode, 1,
                         result.stderr.decode("utf-8", "replace"))
        self.assertIn("至少为 1", result.stderr.decode("utf-8"))



if __name__ == "__main__":
    unittest.main()
