# CloudShelf 1.2 · Documentation workshop

CloudShelf is a fictional shared drive. Its UI and API are examples for editorial practice. The Python exercise runs offline.

| Document | What you can do |
| --- | --- |
| [Quick start](docs/quick-start/index.md) | Publish your first file |
| [User guide](docs/user-guide/user-guide.md) | Grant and revoke access |
| [Developer guide](docs/developer-guide/developer.md) | Build an offline file inventory |
| [API guide](docs/api-guide/api-guide.md) | Walk through a paginated request |
| [API reference](docs/api-reference/reference.md) | Check fields, limits and errors |
| [Application note](docs/application-note/AN-001.md) | Diagnose a missing file in an export |
| [Release notes](docs/release-notes/releases.md) | Prepare for version 1.2 |

## Run the demo

Start a branch with `git switch -c docs/editorial-review`. Review only docs/ for intentional spelling and grammar errors. Leave commands, identifiers and sample data intact. Compare your findings with [the facilitator key](workshop/key.md) after review.

## Publication structure

[docspace.yml](docspace.yml) orders the seven DocLeaves. Each folder under [docs](docs/) holds its own docleaf.yml and Markdown sources. The [Quick Start DocLeaf](docs/quick-start/docleaf.yml) shows a level 1 topic with two level 2 children. Each sibling list starts at index 1. Resolve topic paths relative to the DocLeaf and keep titles identical to Markdown H1 headings.

To add a topic, put the Markdown file beside its DocLeaf and insert an entry under the appropriate parent’s children. Renumber siblings in reading order. Each guide supports 2–10 topics. The YAML conventions are specific to this demo.

## Generate the site

From the repository root with Python 3.10 or later, run the following commands in a virtual environment.

```sh
python -m pip install PyYAML==6.0.3
python release.py
python -m mkdocs serve
```

The release runner executes [dsc_release.yml](dsc_release.yml) in order. It installs dependencies, generates navigation and the landing page, validates topics and examples, then builds HTML in site/. Preview at http://127.0.0.1:8000.

Commit the generated mkdocs.yml and docs/index.md with source changes. CI regenerates both files and checks for differences. Submit a pull request for peer review. Close practice pull requests without merging to preserve the exercise.
