---
name: PurpleAir API Watcher

on:
  schedule: weekly on monday
  workflow_dispatch:
  skip-if-match:
    query: "is:pr is:open head:automation/purpleair-api-sync label:automated-pr"

permissions:
  actions: read
  contents: read
  copilot-requests: write

safe-outputs:
  noop:
    report-as-issue: true
  create-pull-request:
    title-prefix: "[api-sync]"
    labels:
      - automated-pr
    draft: true
    preserve-branch-name: true
    if-no-changes: ignore

timeout-minutes: 30
max-ai-credits: 40

network:
  allowed:
    - defaults
    - python
    - api.purpleair.com

tools:
  edit:
  bash: true

model: sonnet
imports:
  - carlkidcrypto/shared-workflows/shared/copilot-defaults.md@e3c8f17974d590acbc50a16212b2837510ea45ef
  - carlkidcrypto/shared-workflows/shared/safe-outputs-pr.md@e3c8f17974d590acbc50a16212b2837510ea45ef
  - carlkidcrypto/shared-workflows/shared/pr-preflight-checklist.md@e3c8f17974d590acbc50a16212b2837510ea45ef
---

## PurpleAir API Watcher and Auto-Sync

Monitor the PurpleAir API documentation at https://api.purpleair.com/ for changes and automatically keep both the Python package (`python/purpleair_api/`) and the C++17 SWIG core (`swig/`, propagated to Python, JavaScript, C#, and Go) in sync with the upstream API.

## Goals

- Detect new, removed, obsolete, or renamed sensor field names from the API documentation.
- Detect new, removed, or changed API endpoints, query/body parameters (including `privacy`, `|dN` decimal precision modifiers, and `/history/csv` variants), and rate-limit or response-behavior changes in the changelog.
- Detect new or changed HTTP status codes and error payload conventions (such as HTTP `200 DataInitializingError` JSON payloads, `402`, `405`, `415`, `429`).
- Reflect confirmed changes in **both** Python (`python/purpleair_api/`) and the C++17 SWIG core (`swig/include/` & `swig/src/`), with matching exports and unit tests across Python, JavaScript, C#, and Go.
- Keep `docs/purpleair_api_snapshot.txt` as a deterministic plain-text content snapshot to track what was last seen.
- Open a PR only when meaningful changes are found.

## Steps

### 1. Fetch the current API documentation

`https://api.purpleair.com/` is a client-side apiDoc SPA (curling `/` returns only an empty navbar shell). The complete machine-readable specification lives at `api_project.json` (version + `header.content` changelog) and `api_data.json` (all endpoints, headers, parameters, fields, success schemas, and error tables). Retrieve both JSON files:

```bash
mkdir -p /tmp/gh-aw/agent
curl -fsSL "https://api.purpleair.com/api_project.json" -o /tmp/gh-aw/agent/api_project.json
curl -fsSL "https://api.purpleair.com/api_data.json" -o /tmp/gh-aw/agent/api_data.json
```

If either fetch fails (non-zero exit, empty file, or invalid JSON), log the failure, skip all further steps, and end cleanly without opening a PR.

Extract a deterministic human-readable text snapshot from `api_project.json` and `api_data.json` — including `header.content` (changelog), endpoint descriptions, and all `header`, `parameter`, `success`, and `error` sections:

```bash
python3 - <<'EOF'
import json, re

with open("/tmp/gh-aw/agent/api_project.json", "r", encoding="utf-8") as f:
    proj = json.load(f)
with open("/tmp/gh-aw/agent/api_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

def clean_html(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()

lines = [f"PurpleAir API v{proj.get('version', 'unknown')} - {proj.get('title', '')}", ""]
header_content = clean_html((proj.get("header") or {}).get("content", ""))
if header_content:
    lines.extend(["## Header / Changelog", header_content, ""])
for ep in sorted(data, key=lambda e: (e.get("group", ""), e.get("url", ""), e.get("type", ""))):
    lines.append(f"## {ep.get('type', '').upper()} {ep.get('url', '')} [{ep.get('group', '')}] {ep.get('title', '')}")
    desc = clean_html(ep.get("description", ""))
    if desc:
        lines.append(f"  [description] {desc}")
    for sec_name in ("header", "parameter", "success", "error"):
        sec = ep.get(sec_name) or {}
        for grp_name, flist in sorted((sec.get("fields") or {}).items()):
            lines.append(f"  [{sec_name}:{grp_name}]")
            for fld in flist:
                lines.append(f"    - {fld.get('field', '')} ({fld.get('type', '')}): {clean_html(fld.get('description', ''))}")
    lines.append("")

with open("/tmp/gh-aw/agent/api_current_text.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines).strip() + "\n")
EOF
```

### 2. Compare with the stored snapshot

Check whether a previous snapshot file exists at `docs/purpleair_api_snapshot.txt` in the repository.

- If the file does not exist yet, treat the entire current content as "new" and proceed to update steps.
- If the file exists, compute a diff:
  ```bash
  diff docs/purpleair_api_snapshot.txt /tmp/gh-aw/agent/api_current_text.txt > /tmp/gh-aw/agent/api_diff.txt || true
  ```
  If `/tmp/gh-aw/agent/api_diff.txt` is empty (no diff), log "No API documentation changes detected." and stop cleanly with no file edits.

### 3. Analyze the diff for actionable changes

Read the diff and the full current text (`## Header / Changelog` plus all endpoint `parameter`, `success`, and `error` sections) to identify:

**Changelog & behavioral updates** — Inspect `## Header / Changelog` for `What's new in ...` entries describing breaking or behavioral changes (e.g., error responses returned with HTTP `200`, new HTTP status codes, field formatting syntax like `|dN`, response encoding changes, rate-limit updates, proxy/host restrictions).

**HTTP status codes & error handling** — Compare all documented HTTP error status codes across `[error:*]` sections against `ERROR_CODES_LIST` and `SUCCESS_CODE_LIST` in **both** `python/purpleair_api/PurpleAirAPIConstants.py` and `swig/src/PurpleAirAPIHelpers.cpp`. Verify that non-error HTTP status codes that carry JSON `"error"` payloads (such as HTTP `200 DataInitializingError`) are detected without breaking CSV responses.

**Field names** — Look for any sensor data field names across `sensors` and `groups` endpoints (including station status, environmental, miscellaneous, PM1.0/PM2.5/PM10.0, visibility/haze like `scattering_coefficient`/`deciviews`/`visual_range`, particle count, and `_a`/`_b`/`_atm`/`_cf_1`/`_alt`/average variants). Ignore response-only wrapper keys (`sensor_index`, `stats`, `stats_a`, `stats_b`). Flag obsolete fields (such as ThingSpeak `primary_id_a`..`secondary_key_b`) with comments rather than deleting them.

**Endpoints & parameters** — Look for new or changed `GET`, `POST`, `PUT`, `DELETE` endpoint paths and parameters across Keys (`/v1/keys`), Organizations (`/v1/organization`), Sensors (`/v1/sensors`, `/v1/sensors/:sensor_index`, `/history`, `/history/csv`), and Groups (`/v1/groups`, `/v1/groups/:group_id`, `/members`, `/members/:member_id`, `/history`, `/history/csv`), including optional parameters like `privacy` and `csv_data_format`.

Classify changes as:
- **New fields**: present in the API docs but missing from `ACCEPTED_FIELD_NAMES_DICT` (`python/purpleair_api/PurpleAirAPIConstants.py`) or `get_accepted_field_names()` (`swig/src/PurpleAirAPIHelpers.cpp`).
- **Removed or obsolete fields**: present in `ACCEPTED_FIELD_NAMES_DICT` / `get_accepted_field_names()` but marked obsolete or no longer mentioned in the API docs.
- **Renamed fields**: strong indication that a field was renamed.
- **New/changed HTTP error codes or response error handling**: missing from `ERROR_CODES_LIST` / `SUCCESS_CODE_LIST` or error-payload handling in Python or C++.
- **New or changed endpoints/parameters**: changes to endpoint URLs, HTTP methods, query/body parameters, or CSV variants across Python and C++17 SWIG.
- **Description/comment improvements**: updated wording or added details about what a field or endpoint means.

If none of these actionable changes are identified from the diff, log "API documentation changed but no actionable code updates required." and proceed only to update the snapshot file (step 4), then stop without opening a PR.

### 4. Update the snapshot file

Overwrite `docs/purpleair_api_snapshot.txt` with the contents of `/tmp/gh-aw/agent/api_current_text.txt`. This must happen on every run where the content has changed, regardless of whether code changes were also made.

### 5. Apply code updates (Python + C++17 SWIG -> JS / C# / Go)

Keep Python and C++17 SWIG in 1:1 parity for every actionable change:

**For new fields**:
- Add an entry to `ACCEPTED_FIELD_NAMES_DICT` in `python/purpleair_api/PurpleAirAPIConstants.py` (`0` for int, `0.0` for float, `""` for string, under the appropriate comment group).
- Add the exact same field name to `get_accepted_field_names()` in `swig/src/PurpleAirAPIHelpers.cpp` so JavaScript, C#, and Go stay in 1:1 parity.

**For removed or obsolete fields**:
- Do NOT delete existing entries from `ACCEPTED_FIELD_NAMES_DICT` or `get_accepted_field_names()`. Instead, add a `# NOTE:` / `// NOTE:` comment noting the removal/obsolescence as of `<date>`.

**For renamed fields**:
- Do NOT rename existing entries in place. Flag the old entry with a comment and add the new name as an additional entry.

**For HTTP status codes & error payload handling**:
- Update `ERROR_CODES_LIST` / `SUCCESS_CODE_LIST` in **both** `python/purpleair_api/PurpleAirAPIConstants.py` and `swig/src/PurpleAirAPIHelpers.cpp`.
- Keep JSON `"error"` payload detection synchronized between `python/purpleair_api/PurpleAirAPIHelpers.py` and `has_api_error_payload()` in `swig/src/PurpleAirAPIHelpers.cpp`.

**For new or changed endpoints/parameters**:
- Update `python/purpleair_api/PurpleAirReadAPI.py` / `PurpleAirWriteAPI.py` and `swig/include/PurpleAirReadAPI.h`, `swig/src/PurpleAirReadAPI.cpp`, `swig/include/PurpleAirWriteAPI.h`, `swig/src/PurpleAirWriteAPI.cpp` with backward-compatible default parameters (avoiding ambiguous SWIG overloads across Python, JS, C#, and Go).
- If new helper functions are added to `swig/include/PurpleAirAPIHelpers.h`, export them in `javascript/index.js` and keep `%template(StringVector)` in `swig/interface/purpleairapi_helpers.i`.

**Tests & local verification**:
- Add/update unit tests in `python/tests/`, `javascript/tests/purpleairapi.test.js`, `csharp/tests/PurpleAirAPITests.cs`, and `go/tests/purpleairapi_test.go`.
- Format changed Python files with Black (`--line-length 100`) and run `pytest` on modified Python tests:
  ```bash
  if ! command -v black >/dev/null 2>&1; then
    python3 -m pip install --quiet black
  fi
  black --line-length 100 python/purpleair_api/ python/tests/
  PYTHONPATH=python python3 -m pytest python/tests/test_purpleair_api_constants.py python/tests/test_purpleair_api_helpers.py python/tests/test_purpleair_read_api.py -q || true
  ```
- If `g++` is installed, syntax-check modified C++17 files with `g++ -std=c++17 -Wall -Wextra -Iswig/include -c ...`. If `swig` is installed, verify wrapper generation against `swig/interface/purpleairapi_base.i` and `swig/interface/purpleairapi_go.i`.

### 6. Create a pull request

Stage **only** modified target files (`git add <file>` — never `git add -A` or `git add .`, to avoid accidentally staging untracked inline skills under `.github/skills/`).

If any files were changed (code or snapshot), create or update a PR:

- Branch: `automation/purpleair-api-sync`
- Base: `main`
- Title style: `[api-sync] Sync with PurpleAir API documentation <YYYY-MM-DD>`

PR body must include:

- Date the API specification (`api_project.json` + `api_data.json`) was fetched and API version.
- Summary of what changed in the diff (changelog updates, error codes, new/obsolete fields, endpoint/parameter changes).
- List of files modified across Python, C++17 SWIG, JS, C#, Go, and `docs/purpleair_api_snapshot.txt`.
- A note that removed/obsolete fields were flagged with comments rather than deleted, and that renames require human review before merging.
- Local verification summary and any follow-up items for a human reviewer.

## Constraints

- Only modify target files under `python/purpleair_api/`, `python/tests/`, `swig/`, `javascript/`, `csharp/tests/`, `go/tests/`, and `docs/purpleair_api_snapshot.txt` as needed for confirmed API changes.
- Do not delete existing field entries from `ACCEPTED_FIELD_NAMES_DICT` or `get_accepted_field_names()`; use comments to flag suspected removals or obsoletions.
- Do not rename existing fields without explicit human approval; add the new name instead.
- Preserve backward compatibility when adding parameters or methods in Python and C++17 SWIG (use default arguments at the end of signatures and avoid ambiguous SWIG overloads).
- Never run `git add -A` or `git add .`; always stage only modified target files explicitly.
- If `api_project.json` or `api_data.json` is unreachable or returns an error, stop without modifying any files.
- If no actionable code changes are found, still update the snapshot file if the page content changed, but do not open a PR solely for the snapshot update — commit it to the automation branch silently.
- Keep all Python code Black-formatted with line length 100.
- Always include the snapshot file update in the same PR as any code changes.
