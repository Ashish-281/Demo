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
        assert leaf["id"] not in ids and leaf["title"] == space["title"], path
        ids.add(leaf["id"])
        assert 2 <= len(leaf["topics"]) <= 10, path
        items = []
        for index, topic in enumerate(leaf["topics"], 1):
            assert topic["index"] == index, (path, index)
            source = (path.parent / topic["source"]).resolve().relative_to(Path("docs").resolve())
            assert source not in sources, source
            assert (Path("docs") / source).read_text(encoding="utf-8").splitlines()[0] == "# " + topic["title"], source
            sources.add(source)
            items.append({topic["title"]: source.as_posix()})
        assert space["order"] not in entries, path
        entries[space["order"]] = {space["title"]: items}
    assert set(entries) == set(range(1, 8))
    assert sources == {p.relative_to("docs") for p in Path("docs").rglob("*.md")}
    return yaml.safe_dump({"nav": [entries[i] for i in sorted(entries)]}, allow_unicode=True, sort_keys=False)


if __name__ == "__main__":
    config = Path("mkdocs.yml")
    header = config.read_text(encoding="utf-8").split("nav:\n")[0]
    config.write_text(header + navigation(), encoding="utf-8")
