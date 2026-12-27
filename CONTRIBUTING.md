# Contributing to diffquill

Thanks for helping improve diffquill. This project aims to stay small, well-tested, and friendly to first-time contributors.

## Setup

```bash
git clone https://github.com/pornlsy2004-ux/diffquill.git
cd diffquill
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
ruff check .
```

## Testing on Windows

Activate the environment from PowerShell with `.\.venv\Scripts\Activate.ps1`,
then run `python -m pytest`. Treat tracked file names from Git as paths when
asserting against local paths. Tests that capture Git output decode it as UTF-8.

## Workflow

1. Pick an issue (look for `good first issue`) or open one describing your idea.
2. Fork and create a branch: `git checkout -b feat/short-name`
3. Add tests for new behavior. Prefer the `fake` provider — no network in unit tests.
4. Run `pytest` and `ruff check .` before opening a PR.
5. Keep commits Conventional where practical (`feat:`, `fix:`, `docs:`, `test:`).

## Code style

- Python 3.9+ compatible typing
- Sparse comments; public APIs should be clear from names and docstrings where needed
- Do not commit API keys or `.env` files

## Reporting bugs

Use the Bug Report issue template. Include OS, Python version, provider, and a minimal reproduction (redact secrets).

## Code of conduct

By participating you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
