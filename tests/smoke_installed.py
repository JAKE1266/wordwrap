"""已安装冒烟:在仓库外验证真实 wheel 装出来的 wordwrap 可用。

CI 离线安装 wheel 后、于仓库外目录运行;本地安装后也可直接执行::

    python tests/smoke_installed.py
"""

import importlib.metadata as metadata
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from wordwrap import __version__, wrap_text
from wordwrap._vendor.cjktable import width

PACKAGE = "wordwrap"
COMMAND = "wordwrap"
VERSION = "1.0.0"

dist = metadata.distribution(PACKAGE)
assert dist.version == VERSION == __version__
assert dist.metadata["Requires-Python"] == ">=3.9"
assert dist.metadata.get_all("Requires-Dist") is None
files = {str(item) for item in dist.files or []}
top_levels = {
    name.split("/", 1)[0] for name in files
    if not name.split("/", 1)[0].endswith(".dist-info")
    and not name.startswith("../")
}
assert top_levels == {PACKAGE}, top_levels
# cjktable 已内嵌:wheel 里不能有顶层 cjktable,且必须带上它的许可证
assert not any(path.startswith("cjktable/") for path in files)
assert any(path.endswith("_vendor/cjktable/LICENSE") for path in files)
entry_name = next(name for name in files if name.endswith("entry_points.txt"))
entry_points = dist.locate_file(entry_name).read_text(encoding="utf-8")
assert "wordwrap = wordwrap.cli:main" in entry_points

executable_name = "wordwrap.exe" if os.name == "nt" else "wordwrap"
root = Path(sys.executable).parent
candidates = [root / executable_name, root / "Scripts" / executable_name]
executable = next((path for path in candidates if path.is_file()), None)
assert executable is not None, candidates

# 模拟旧编码控制台(英文 Windows 的 cp1252):中文输出必须是 UTF-8,且不崩溃
env = os.environ.copy()
env["PYTHONIOENCODING"] = "cp1252:strict"
env["PYTHONUTF8"] = "0"
env["PYTHONPATH"] = ""


def run(*args):
    """运行并断言成功,返回按 UTF-8 解码的 (stdout, stderr)。"""
    result = subprocess.run(args, env=env, capture_output=True)
    stdout = result.stdout.decode("utf-8")
    stderr = result.stderr.decode("utf-8", errors="replace")
    assert result.returncode == 0, stderr
    return stdout, stderr


def run_raw(*args):
    """运行并返回 CompletedProcess(不要求成功)。"""
    return subprocess.run(args, env=env, capture_output=True)


assert run(sys.executable, "-m", PACKAGE, "--version")[0].strip() == f"{COMMAND} {VERSION}"
assert run(str(executable), "--version")[0].strip() == f"{COMMAND} {VERSION}"
assert COMMAND in run(sys.executable, "-m", PACKAGE, "--help")[0]

with tempfile.TemporaryDirectory() as tmp:
    article = Path(tmp) / "article.txt"
    article.write_text("hello 中文 world,这是一段用于演示的文本", encoding="utf-8")
    lines = wrap_text(article.read_text(encoding="utf-8"), columns=20)
    assert all(width(line) <= 20 for line in lines)
    out = run(sys.executable, "-m", PACKAGE, str(article), "--columns", "20")[0]
    assert all(width(line) <= 20 for line in out.splitlines()) and "中文" in out
result = run_raw(sys.executable, "-m", PACKAGE, "--columns", "0")
assert result.returncode == 1
assert "至少为 1" in result.stderr.decode("utf-8")
print(f"{COMMAND} installed smoke: OK")
