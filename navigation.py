"""Build MkDocs navigation from the CloudShelf demo manifests."""
import yaml
from pathlib import Path


def navigation():
    entries = {}
    sources = set()
    ids = set()
    for path in Path("spaces").glob("*/docspace.yml"):
        space = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert space["id"] == path.parent.name and space["version"] == "1.2", path
        assert space["leaves"] == ["docleaf.yml"], path
        leaf = yaml.safe_load((path.parent / space["leaves"][0]).read_text(encoding="utf-8"))
        source = (path.parent / leaf["source"]).resolve().relative_to(Path("docs").resolve())
        assert source not in sources and leaf["id"] not in ids, path
        assert (Path("docs") / source).read_text(encoding="utf-8").splitlines()[0] == "# " + leaf["title"], path
        sources.add(source)
        ids.add(leaf["id"])
        assert space["order"] not in entries, path
        entries[space["order"]] = f'  - {space["title"]}: {source.as_posix()}'
    assert set(entries) == set(range(1, 8))
    assert sources == {p.relative_to("docs") for p in Path("docs").glob("*.md")}
    return "nav:\n" + "".join(entries[i] + "\n" for i in sorted(entries))


if __name__ == "__main__":
    config = Path("mkdocs.yml")
    header = config.read_text(encoding="utf-8").split("nav:\n")[0]
    config.write_text(header + navigation(), encoding="utf-8")
