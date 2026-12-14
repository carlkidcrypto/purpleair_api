---
name: Coverage Autofix Python
on:
  schedule:
    - cron: "0 9 */3 * *"
  workflow_dispatch:
  skip-if-match:
    query: 'is:pr is:open head:automation/coverage-autofix-python label:automated-pr'
permissions:
  actions: read
  contents: read
  copilot-requests: write
safe-outputs:
  noop:
    report-as-issue: true
  create-pull-request:
    title-prefix: "[coverage-autofix-py] "
    labels: [automated-pr]
    draft: true
    preserve-branch-name: true
    if-no-changes: "ignore"
    allowed-base-branches: [main]
  add-labels:
    target: "*"
    allowed: [coverage, tests, python]
    max: 3
timeout-minutes: 20
max-ai-credits: 40
model: sonnet
network:
  allowed: [defaults, python]
tools:
  edit:
  bash: true
imports:
  - carlkidcrypto/shared-workflows/shared/copilot-defaults.md@8547acd05c15c5727e663fb842576fc190030684
  - carlkidcrypto/shared-workflows/shared/safe-outputs-pr.md@8547acd05c15c5727e663fb842576fc190030684
  - carlkidcrypto/shared-workflows/shared/codecov-coverage.md@8547acd05c15c5727e663fb842576fc190030684
  - carlkidcrypto/shared-workflows/shared/pr-preflight-checklist.md@8547acd05c15c5727e663fb842576fc190030684
---

# Coverage Checks And Suggested Fixes

Run an end-to-end coverage health check for Python tests, then propose and
implement minimal, safe fixes that improve coverage and reliability.

## Hard Requirements

- Focus only on this repository; limit each run to at most 1 target test file (1–3 focused test cases).
- Prefer tests first when improving coverage; if no meaningful change is needed, emit `noop`.
- Do not open a new pull request if an open automation PR already exists for `automation/coverage-autofix-python`.

## Coverage Check Procedure

Use the pre-fetched Codecov summary (`/tmp/gh-aw/agent/codecov/summary.md`, dashboard: https://app.codecov.io/gh/carlkidcrypto/purpleair_api) as the primary source of missed/partial lines in `purpleair_api/*.py`.

If Codecov data is unavailable or you need to confirm locally:
1. Run the static gap analyzer: `python3 .github/scripts/analyze_python_coverage_gaps.py`
2. Or run local coverage:
   ```bash
   python -m pip install -r tests/requirements.txt coverage requests_mock
   cd tests && coverage run -m unittest && coverage xml -o coverage.xml && coverage report
   ```
3. Target: act if Python coverage is below 99% or tests reveal clear reliability gaps.

## Fix Strategy

- Prioritize uncovered branches/paths in `purpleair_api/*.py`, brittle/flaky tests in `tests/`, or small correctness fixes.
- Test files live in `tests/` (unittest style, e.g. `tests/test_purpleair_read_api.py`); use `requests_mock` for HTTP mocking.
- Format modified Python files with `black` before opening the PR.

## Pull Request Output

- Branch: `automation/coverage-autofix-python` (base: `main`)
- Title: `[coverage-autofix-py] <short summary>`
- Include Python coverage before/after (if measurable), summary of tests added/updated, and any limitations.
- Best-effort supplemental labels: `coverage`, `tests`, `python` (non-critical if labeling fails).

