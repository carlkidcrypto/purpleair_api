---
name: Python Version Watcher

on:
  schedule:
    - cron: "0 9 1 * *"
  workflow_dispatch:
  skip-if-match:
    query: "is:pr is:open head:automation/python-version-watcher label:automated-pr"

permissions:
  actions: read
  contents: read
  copilot-requests: write

timeout-minutes: 15
max-ai-credits: 25
model: sonnet

safe-outputs:
  create-pull-request:
    allowed-files:
      - python/setup.cfg
      - python/pyproject.toml
      - .github/workflows/python_test.yml

imports:
  - carlkidcrypto/shared-workflows/shared/python-version-watcher-core.md@20fd5b4b0a3d53a9090c80a8e3c87577a9166620
  - carlkidcrypto/shared-workflows/shared/pr-preflight-checklist.md@20fd5b4b0a3d53a9090c80a8e3c87577a9166620
---

## Repository Targets

- `python/setup.cfg` (`python_requires` range `>=<min>,<3.<max_minor + 1>`, `[tool:black]` `target-version` list)
- `python/pyproject.toml` (`requires-python` / classifiers if applicable)
- `.github/workflows/python_test.yml` (`python-version` matrix list)
- Keep `.github/workflows/python_sphinx_build.yml` on Python 3.14+.
- Branch: `automation/python-version-watcher` against `main`.
