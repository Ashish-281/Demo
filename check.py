import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from navigation import navigation

config, home = navigation()
assert Path("mkdocs.yml").read_text(encoding="utf-8") == config
assert Path("docs/index.md").read_text(encoding="utf-8") == home

docs = Path("docs")
pages = list(docs.rglob("*.md"))

for path in pages + [Path("README.md")]:
    body = path.read_text(encoding="utf-8")
    assert body.startswith("# "), path
    if path in pages:
        assert path.name in Path("mkdocs.yml").read_text()
    for target in re.findall(r"\]\(([^)]+)\)", body):
        assert (path.parent / target).exists(), (path, target)
    for block in re.findall(r"```json\n(.*?)```", body, re.S):
        json.loads(block)

code = (docs / "developer-guide" / "developer.md").read_text().split("```python\n")[1].split("```")[0]
for example in ("fixture", "csv"):
    body = (docs / "developer-guide" / (example + ".md")).read_text(encoding="utf-8")
    code += "\n" + body.split("```python\n")[1].split("```")[0]
with tempfile.TemporaryDirectory() as tmp:
    result = subprocess.check_output([sys.executable, "-c", code], text=True, cwd=tmp)
    assert (Path(tmp) / "inventory.csv").read_text().splitlines() == ["id,name", "f1,brief.pdf", "f2,budget.csv"]
assert result.splitlines() == ["f1 brief.pdf", "f2 budget.csv"]
print("Indexed pages, local links, JSON and inventory output passed.")
