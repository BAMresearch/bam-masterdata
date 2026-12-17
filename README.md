<h1 align="center">
  <picture>
    <source srcset="https://github.com/BAMresearch/bam-masterdata/raw/main/docs/assets/bammasterdata_blue_transparent_text.png">
    <img src="https://github.com/BAMresearch/bam-masterdata/raw/main/docs/assets/bammasterdata_blue_transparent_text.png"
         alt="BAM Masterdata"
         style="width: 25rem">
  </picture>
</h1>


<h4 align="center">

[![CI Status](https://github.com/BAMresearch/bam-masterdata/actions/workflows/actions.yml/badge.svg)](https://github.com/BAMresearch/bam-masterdata/actions/workflows/actions.yml/badge.svg)
[![Coverage](https://coveralls.io/repos/github/BAMresearch/bam-masterdata/badge.svg?branch=main)](https://coveralls.io/repos/github/BAMresearch/bam-masterdata/badge.svg?branch=main)
[![PyPI versions](https://img.shields.io/pypi/v/bam-masterdata)](https://img.shields.io/pypi/v/bam-masterdata)
[![Python supported versions](https://img.shields.io/pypi/pyversions/bam-masterdata)](https://img.shields.io/pypi/pyversions/bam-masterdata)

</h4>

`bam-masterdata` is a Python framework for defining, validating, exchanging and deploying scientific data models, and for creating and managing research data using those models.

If you want to install it, do:
```sh
pip install bam-masterdata
```

## Development

If you want to develop locally this package, clone the project and enter in the workspace folder:

```sh
git clone https://github.com/BAMresearch/bam-masterdata.git
cd bam-masterdata
```

We recommend using `uv` to manage your virtual environment and the dependencies, as well as using
Python 3.14:

```sh
uv venv --python 3.14
```

Activate the environment:

- *Linux/MacOS*

  ```sh
  source .venv/bin/activate
  ```

- *Windows*

  ```sh
  .venv\Scripts\activate
  ```

With the virtual environment activated, make sure to install the optional dependencies:

```sh
uv sync --all-extras
```

### Run the tests

You can locally run the tests by doing:

```sh
python -m pytest -sv tests
```

where the `-s` and `-v` options toggle the output verbosity.

You can also generate a local coverage report:

```sh
python -m pytest --cov=src tests
```

### Run auto-formatting and linting

We use [Ruff](https://docs.astral.sh/ruff/) for formatting and linting the code following the rules specified in the `pyproject.toml`. You can run locally:

```sh
ruff check .
```

This will produce an output with the specific issues found. In order to auto-fix them, run:

```sh
ruff format .
```

If some issues are not possible to fix automatically, you will need to visit the file and fix them by hand.

### Pre-commit hooks (recommended)

We use `pre-commit` to run fast checks automatically on every commit (formatting, linting, secrets scanning, and a repository-specific policy check).

Install once:

```sh
pip install pre-commit
pre-commit install
```

(Optional) Run on the whole repo:

```sh
pre-commit run --all-files
```

**Secrets baseline:** the repository uses `.secrets.baseline`. If you add new secrets intentionally (rare), update the baseline:

```sh
detect-secrets scan > .secrets.baseline
```

### Documentation on GitHub Pages

The documentation is built with [Zensical](https://zensical.org/) and published on [GitHub Pages](https://bamresearch.github.io/bam-masterdata/).

From the repository root, install the dependencies using the same locked versions as the deployment workflow:

```bash
uv sync --locked --all-extras --python 3.12
```

Start the local documentation server:

```bash
uv run --no-sync zensical serve
```

Open [http://localhost:8000](http://localhost:8000). Changes to the documentation are automatically reflected in the browser.

To generate a clean static build in the `site/` directory, run:

```bash
uv run --no-sync zensical build --clean
```

## Schema Explorer

The Schema Explorer is an interactive web application for browsing and
visualizing the BAM Masterdata schemas.

It supports:
- Exploring object types and their properties.
- Visualizing inheritance relationships.
- Searching and navigating between object types.
- Switching between datamodel versions (v0 and v1).

For development instructions, see [Schema Explorer](frontend/README.md).

## AI-assisted development

This repository provides a multi-agent development workflow for [OpenAI Codex](https://developers.openai.com/codex/) in VS Code.

- `AGENTS.md`: Project-wide development instructions.
- `.codex/agents/`: Specialized agents for requirements, design, implementation, testing, and review.
- `.agents/skills/`: Reusable development workflows.

To work on a datamodel GitHub issue, open the repository in VS Code with the Codex extension and run:

```text
$implement-datamodel-issue

Issue: BAMresearch/bam-masterdata#442
```

The workflow analyzes the issue, proposes a design for approval, implements the changes, and performs independent testing and review. It does not pushes the changes to GitHub.


## Package architecture

```mermaid
flowchart TD
    DM["Python datamodel"] --> R["SchemaRegistry"]
    R --> S["SchemaSelection"]
    R --> I["Object instances"]

    S --> SE["Schema export"]
    S --> SY["Schema synchronization"]
    S --> EX["Schema Explorer"]

    P["Parsers"] --> A["Archive"]
    I --> A
    A --> IE["Archive export"]
    A --> U["Upload and update"]

    SE --> F["JSON / Excel / HDF5"]
    IE --> F

    SY --> O["openBIS integration"]
    U --> O
```