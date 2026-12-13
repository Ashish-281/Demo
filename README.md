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

Run `python check.py` from the repository root with Python 3.10 or later. For a local site, install with `python -m pip install -r requirements.txt` and run `python -m mkdocs serve`. Open http://127.0.0.1:8000.

Submit a pull request with before-and-after examples. Ask a peer to check the rendered pages and technical meaning before merging. Keep main as a reusable exercise by closing practice pull requests without merging.
