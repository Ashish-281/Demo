"""Generate MkDocs navigation and the landing page from the publication tree."""
from pathlib import Path
import yaml

DOCS = Path("docs")


def load(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def indexed(items):
    for number, item in enumerate(items, 1):
        assert item["index"] == number, item
        yield item


def navigation():
    space = load(Path("docspace.yml"))
    pages, leaves, ids = set(), set(), set()
    nav = [{"Home": "index.md"}]
    title = f'{space["title"]} {space["version"]}'
    home = [f"# {title}", "", "Choose a guide to get started.", ""]
    for ref in indexed(space["docleaves"]):
        path = Path(ref["source"])
        assert path in DOCS.glob("*/docleaf.yml") and path not in leaves, path
        leaves.add(path)
        leaf = load(path)
        assert leaf["id"] not in ids, path
        ids.add(leaf["id"])
        start = len(pages)

        def topics(items, level):
            result = []
            for item in indexed(items):
                assert item["level"] == level, item
                source = path.parent / item["source"]
                assert source.parent == path.parent and source not in pages, source
                assert source.read_text(encoding="utf-8").splitlines()[0] == "# " + item["title"], source
                pages.add(source)
                result.append({item["title"]: source.relative_to(DOCS).as_posix()})
                if item.get("children"):
                    result.append({"Related topics": topics(item["children"], level + 1)})
            return result

        entries = topics(leaf["topics"], 1)
        assert 2 <= len(pages) - start <= 10, path
        nav.append({leaf["title"]: entries})
        home.append(f'- [{leaf["title"]}]({next(iter(entries[0].values()))})')
    assert leaves == set(DOCS.rglob("docleaf.yml")) and len(leaves) == 7
    assert pages == set(DOCS.rglob("*.md")) - {DOCS / "index.md"}
    config = dict(site_name=title, theme="readthedocs", exclude_docs="**/docleaf.yml", nav=nav)
    return yaml.safe_dump(config, sort_keys=False, allow_unicode=True), "\n".join(home) + "\n"


if __name__ == "__main__":
    config, home = navigation()
    Path("mkdocs.yml").write_text(config, encoding="utf-8")
    (DOCS / "index.md").write_text(home, encoding="utf-8")
