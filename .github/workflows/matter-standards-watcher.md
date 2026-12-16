---
name: Matter Standards Watcher
description: Monitor Matter standards releases and propose synchronized converter, test, and documentation updates.
on:
  schedule:
    - cron: "0 9 1 * *"
  workflow_dispatch:
  skip-if-match:
    query: "is:pr is:open head:automation/matter-standards-watcher label:automated-pr"

permissions:
  actions: read
  contents: read
  copilot-requests: write

timeout-minutes: 30
max-ai-credits: 40
model: sonnet

safe-outputs:
  create-pull-request:
    allowed-files:
      - purpleair_api/PurpleAirMatterConverter.py
      - tests/test_purpleair_matter_converter.py
      - purpleair_api/README.rst
      - README.rst
      - docs/**
      - sphinx_docs_build/source/**

imports:
  - carlkidcrypto/shared-workflows/shared/matter-standards-watcher-core.md@1713fb5e0ec5186fb3b94f9e8db228240178ba37
  - carlkidcrypto/shared-workflows/shared/pr-preflight-checklist.md@1713fb5e0ec5186fb3b94f9e8db228240178ba37
---

## Review scope

The repository currently documents Matter 1.5.1 as its baseline. Inspect the current Matter
version, device type IDs, cluster IDs, attribute IDs, enum values, measurement units,
scaling/encoding rules, required and optional cluster mappings, and references in
`purpleair_api/PurpleAirMatterConverter.py`. Check the corresponding behavior in
`tests/test_purpleair_matter_converter.py` and the public explanations in `README.rst`,
`purpleair_api/README.rst`, `docs/**`, and `sphinx_docs_build/source/**`.

## Repository constraints

- Preserve the public API unless the standard requires a change, and do not add support for
  speculative or vendor-specific behavior.
- Do not remove existing mappings solely because a secondary implementation omits them.
- Do not change unrelated PurpleAir API behavior.
- Create the draft PR on branch `automation/matter-standards-watcher` against `main`.
