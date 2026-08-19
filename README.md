# Advent of Code

https://adventofcode.com/

## Environment Setup

### Prerequisites

- [`uv`](https://docs.astral.sh/uv/)

That is the whole list. `uv` manages the Python version, the virtual
environment, and the dependencies from `pyproject.toml` and `uv.lock`.

### Configure the Environment

```bash
uv sync
```

This installs the pinned Python, creates `.venv/`, and installs the
development dependencies.

## Running the "project"

You can launch the `advent-of-code` project with:

```bash
make run
```

You can also jump straight to one day with a year and day pair:

```bash
uv run ./src/main.py 2025 7
```

## Running the "utilities"

You can launch the project utilities with:

```bash
make utils
```

## Linting and Testing

```bash
make lint
make test
```
