"""Check inline Markdown image references. Review caption quality in Visual QA."""

import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def test_markdown_images():
    paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT, text=True)
    tracked = set(paths.split("\0"))
    for name in sorted(tracked):
        if not name.endswith(".md"):
            continue
        page = ROOT / name
        # Skip fenced examples, including the sample in technical-standards.md.
        text = re.sub(r"^ {0,3}(\x60{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1 *$",
                      "", page.read_text(encoding="utf-8"), flags=re.M | re.S)
        for alt, href in re.findall(r"!\[([^\]]*)\]\(([^)]*)\)", text):
            ref = f"{name}: {href}"
            assert alt.strip(), f"Missing image alt text in {ref}"
            url = urlsplit(href.strip())
            path = Path(unquote(url.path))
            assert not (url.scheme or url.netloc or path.is_absolute()), ref
            asset = (page.parent / path).resolve()
            assert asset.is_relative_to(ROOT / "visualizations"), ref
            assert asset.is_file() and asset.relative_to(ROOT).as_posix() in tracked, ref
