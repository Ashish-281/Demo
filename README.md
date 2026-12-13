# CloudShelf 1.2 · Documentation workshop

CloudShelf is a fictional shared drive. Its UI and API are examples for editorial practice. The Python exercise runs offline.

| Document | What you can do |
| --- | --- |
| [Quick start](docs/index.md) | Publish your first file |
| [User guide](docs/user-guide.md) | Grant and revoke access |
| [Developer guide](docs/developer.md) | Build an offline file inventory |
| [API guide](docs/api-guide.md) | Walk through a paginated request |
| [API reference](docs/reference.md) | Check fields, limits and errors |
| [Application note](docs/AN-001.md) | Diagnose a missing file in an export |
| [Release notes](docs/releases.md) | Prepare for version 1.2 |

## Run the demo

Start a branch with `git switch -c docs/editorial-review`. Review only docs/ for intentional spelling and grammar errors. Leave commands, identifiers and sample data intact. Compare your findings with [the facilitator key](workshop/key.md) after review.

With Python 3.10 or later, run `python -m pip install -r requirements.txt` and `python check.py` from the repository root. For a local site, run `python -m mkdocs serve`. Open http://127.0.0.1:8000.

Submit a pull request with before-and-after examples. Ask a peer to check the rendered pages and technical meaning before merging. Keep main as a reusable exercise by closing practice pull requests without merging.

## DocSpace and DocLeaf structure

Each of the seven [spaces](spaces/) defines one publication. This repository uses a sample YAML convention for the exercise. It has not been tested with an internal Bitbucket publisher.

For example, [the developer DocSpace](spaces/developer-guide/docspace.yml) sets the publication ID, title, version, navigation order and leaf list. Its [DocLeaf](spaces/developer-guide/docleaf.yml) indexes three Markdown topics, starting with [the inventory example](docs/developer.md). Resolve each path relative to the manifest that contains it. Keep each topic title identical to its Markdown H1. Each leaf accepts 2–10 topics. List them in reading order with consecutive index values starting at 1.

Edit the Markdown for prose changes. After adding or reordering topics, renumber the entries and run `python navigation.py`. To reorder publications, swap their order values and run `python navigation.py` to regenerate the navigation in mkdocs.yml. Run `python check.py` before committing. CI checks that every Markdown page appears exactly once and that the generated navigation matches the committed configuration.
