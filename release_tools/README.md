# Release Tools

Standardized automation and validation utilities for managing releases, version bumps, and documentation checks across `purpleair_api`.

## Overview

The `release_tools/` directory provides release utilities for `purpleair_api` following the unified `carlkidcrypto` ecosystem standard.

## Available Tools

### `release.sh` & `release_config.json`

`release.sh` is a thin shim pinned to `carlkidcrypto/shared-workflows/scripts/bump_version.py` and configured per repository via `release_tools/release_config.json`. It atomically bumps version strings across all tracked package, source, and documentation files.

- **Validation**: Supports CalSemVer (e.g. `2026.12.10`, `2026.12.10b0`) and SemVer 2.0.0 (`2026.12.10-beta.0`), rejecting invalid leading zeroes in CalSemVer months/days.
- **Auto-detection**: Automatically reads the current version from `version_source` (`python/setup.cfg`) in `release_tools/release_config.json`.
- **Safety checks**:
  - Preserves native PEP 440 vs. SemVer 2.0.0 formatting per manifest (`package.json`, `package-lock.json`, `*.csproj`, and configured `semver_files`).
  - Excludes historical files (`CHANGELOG.md`), generated HTML (`docs/**`), test suites, and Matter 1.5.1 specification files.

### Command-Line Usage

```bash
# Preview changes without modifying files
./release_tools/release.sh --dry-run 2026.12.10

# Bump version and automatically verify code formatting and tests
./release_tools/release.sh --verify 2026.12.10

# Bump version directly
./release_tools/release.sh 2026.12.10
```

### Options

| Flag | Long Option | Description |
| :--- | :--- | :--- |
| `-n` | `--dry-run` | Shows files that would be modified without writing changes. |
| `-v` | `--verify` | Runs Black formatting check on `conf.py` and `verify_commands` from `release_config.json`. |
| `--json` | `--json` | Emits machine-readable JSON output. |
| `-h` | `--help` | Displays help message and examples. |

---

## Managed File Touchpoints

When running `release.sh` in `purpleair_api`, the following files are synchronized:

1. `python/setup.cfg` &mdash; Python package distribution version (`version = <VER>`)
2. `python/pyproject.toml` &mdash; Modern Python build system specification (`version = "<VER>"`)
3. `meson.build` &mdash; Root C++17 Meson build configuration (`version: '<VER>'`)
4. `python/meson.build` &mdash; Python extension Meson build configuration (`version: '<VER>'`)
5. `javascript/package.json` &mdash; Node.js package version (mapped to SemVer format e.g. `YYYY.M.D-alpha.N`)
6. `javascript/package-lock.json` &mdash; Node.js package lock version
7. `csharp/PurpleAirAPI.csproj` &mdash; .NET C# project package version (`<Version>...</Version>`)
8. `sphinx_docs_build/source/conf.py` &mdash; Sphinx documentation release variable (`release = "v<VER>"`)
9. `README.rst` &mdash; Release badge download shield URLs (`v<VER>`)
10. `tools/generate_winget_manifest.py` &mdash; WinGet manifest generator fallback default
11. `python/uv.lock` &mdash; Dependency lockfile package version

### Excluded Files

The following files are intentionally excluded from version bump scripts:
- `CHANGELOG.md` &mdash; Generated and maintained by `auto_change_log.md`
- `docs/html/**`, `docs/html_v*/**` &mdash; Generated documentation artifacts
- `tests/**`, `python/tests/**` &mdash; Test suite files
- External specification files (e.g. CSA Matter 1.5.1 specification references)

---

## Standard Release Checklist

1. **Create a release branch or worktree**:
   ```bash
   git worktree add -b release/v2026.11.11a0 ../purpleair_api-release-v2026.11.11a0 origin/main
   cd ../purpleair_api-release-v2026.11.11a0
   ```
2. **Execute version bump with verification**:
   ```bash
   ./release_tools/release.sh --verify 2026.11.11a0
   ```
3. **Inspect the git status and diff**:
   ```bash
   git diff
   ```
4. **Commit and push using targeted staging**:
   ```bash
   git add <modified-files>
   git commit -m "chore(release): bump version to 2026.11.11a0 across multi-language manifests"
   git push -u origin release/v2026.11.11a0
   ```
5. **Open Pull Request**:
   - Open a PR targeting `main` using `gh pr create`.
   - Monitor CI check status and hand off to maintainer for merging.
