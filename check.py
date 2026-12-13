import json
import re
import subprocess
import sys
from pathlib import Path
from navigation import navigation

assert Path("mkdocs.yml").read_text().endswith(navigation()), "Run python navigation.py"

docs = Path("docs")
pages = list(docs.glob("*.md"))
assert len(pages) == 7
for path in pages + [Path("README.md")]:
    body = path.read_text(encoding="utf-8")
    assert body.startswith("# "), path
    if path in pages:
        assert path.name in Path("mkdocs.yml").read_text()
    for target in re.findall(r"\]\(([^)]+)\)", body):
        assert (path.parent / target).exists(), (path, target)
    for block in re.findall(r"```json\n(.*?)```", body, re.S):
        json.loads(block)

code = (docs / "developer.md").read_text().split("```python\n")[1].split("```")[0]
result = subprocess.check_output([sys.executable, "-c", code], text=True)
assert result.splitlines() == ["f1 brief.pdf", "f2 budget.csv"]
print("Seven pages, local links, JSON and inventory output passed.")
