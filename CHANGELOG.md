Last Updated: 2026-12-30 05:57:56 UTC

# Changelog

<a name="v2026.12.29a0"></a>
## [v2026.12.29a0](https://github.com/carlkidcrypto/purpleair_api/compare/v2026.12.19...v2026.12.29a0) (2026-12-29)

### Changes

#### Build System

- build(deps): Bump peter-evans/create-pull-request from 8.1.3 to 8.1.4 ([#628](https://github.com/carlkidcrypto/purpleair_api/issues/628))

#### Documentation Updates

- docs(readme): add Star History chart ([#634](https://github.com/carlkidcrypto/purpleair_api/issues/634))
- docs(iter-5): document PurpleAirAPI exceptions and property return types ([#620](https://github.com/carlkidcrypto/purpleair_api/issues/620)),
- docs(iter-4): align JS Node/CalSemVer docs and modernize Python tests README ([#619](https://github.com/carlkidcrypto/purpleair_api/issues/619))
- docs(iter-3): fix SWIG g++ compile command and C# dotnet build/test paths ([#618](https://github.com/carlkidcrypto/purpleair_api/issues/618))
- docs(iter-2): fix Python install paths, Python versions, and Sphinx build commands ([#617](https://github.com/carlkidcrypto/purpleair_api/issues/617))
- docs(iter-1): fix Matter docs URLs and Local API return comment in README.rst ([#616](https://github.com/carlkidcrypto/purpleair_api/issues/616))
- docs: add versioned documentation for v2026.12.19 ([#610](https://github.com/carlkidcrypto/purpleair_api/issues/610))
- docs: align HOWTOAI.rst and HOWTO_MATTER.rst with repo layout, pyproject config, and valid RST ([#608](https://github.com/carlkidcrypto/purpleair_api/issues/608))

#### Features

- feat(ci): add compile-time ASan/UBSan POC for C++ core ([#614](https://github.com/carlkidcrypto/purpleair_api/issues/614)) ([#615](https://github.com/carlkidcrypto/purpleair_api/issues/615))

#### Maintenance

- chore(release): v2026.12.29a0 ([#639](https://github.com/carlkidcrypto/purpleair_api/issues/639))
- chore(ci): bump shared-workflows SHA to f28e00b ([#633](https://github.com/carlkidcrypto/purpleair_api/issues/633))
- chore(ci): bump shared-workflows to e81b0e5 and adopt reusable ASan/C#/Go/Node workflows ([#632](https://github.com/carlkidcrypto/purpleair_api/issues/632))
- chore(ci): bump carlkidcrypto/shared-workflows to 15a01813136d ([#627](https://github.com/carlkidcrypto/purpleair_api/issues/627))

#### Updates

- [changelog] Update CHANGELOG.md ([#609](https://github.com/carlkidcrypto/purpleair_api/issues/609))

---
<a name="v2026.12.19"></a>
## [v2026.12.19](https://github.com/carlkidcrypto/purpleair_api/compare/v2026.12.16b0...v2026.12.19) (2026-12-19)

### Changes

#### Bug Fixes

- fix(docs): update .github/README.md links to .github/AI_TOOLING.md ([#603](https://github.com/carlkidcrypto/purpleair_api/issues/603))
- fix(docs): rename .github/README.md to .github/AI_TOOLING.md so GitHub renders root README.rst ([#602](https://github.com/carlkidcrypto/purpleair_api/issues/602))

#### Documentation Updates

- docs(readme): revamp README with project overview, multi-language matrix, and quick starts ([#601](https://github.com/carlkidcrypto/purpleair_api/issues/601))
- docs: add versioned documentation for v2026.12.16b0 ([#594](https://github.com/carlkidcrypto/purpleair_api/issues/594))

#### Features

- feat(api): add Groups read/write & CSV history parity across Python and C++17 SWIG ([#606](https://github.com/carlkidcrypto/purpleair_api/issues/606))

#### Maintenance

- chore(aw): upgrade gh-aw to v1.4.8 and recompile agentic workflows ([#604](https://github.com/carlkidcrypto/purpleair_api/issues/604))
- chore(release): bump version to 2026.12.19 and sync software requirements ([#600](https://github.com/carlkidcrypto/purpleair_api/issues/600))
- chore(ci): bump shared-workflows to e3c8f17 and adopt reusable_go_publish ([#596](https://github.com/carlkidcrypto/purpleair_api/issues/596))

#### Sync

- [api-sync] Sync with PurpleAir API documentation 2026-12-19 ([#605](https://github.com/carlkidcrypto/purpleair_api/issues/605))

#### Updates

- [changelog] Update CHANGELOG.md ([#593](https://github.com/carlkidcrypto/purpleair_api/issues/593))

---
<a name="v2026.12.16b0"></a>
## [v2026.12.16b0](https://github.com/carlkidcrypto/purpleair_api/compare/v2026.12.10b0...v2026.12.16b0) (2026-12-16)

### Changes

#### Documentation Updates

- docs: add versioned documentation for v2026.12.10b0 ([#573](https://github.com/carlkidcrypto/purpleair_api/issues/573))

#### Maintenance

- chore(release): bump version to v2026.12.16b0 ([#590](https://github.com/carlkidcrypto/purpleair_api/issues/590))
- chore(ci): bump shared-workflows SHA to 1713fb5 and remove duplicated winget generator ([#589](https://github.com/carlkidcrypto/purpleair_api/issues/589))
- chore(sonar): include tests and release_tools in SonarCloud analysis ([#587](https://github.com/carlkidcrypto/purpleair_api/issues/587))
- chore(release): migrate release_tools/release.sh to shared-workflows bump_version_shim ([#586](https://github.com/carlkidcrypto/purpleair_api/issues/586))
- chore: migrate NuGet and Python test workflows to shared-workflows ([#585](https://github.com/carlkidcrypto/purpleair_api/issues/585))
- chore: adopt shared-workflows DRY wave 3 (a4fd4c8) ([#584](https://github.com/carlkidcrypto/purpleair_api/issues/584))
- chore: adopt shared-workflows DRY wave 2 (8547acd) ([#583](https://github.com/carlkidcrypto/purpleair_api/issues/583))
- chore: prune drifted local agents and wrap release.sh ([#581](https://github.com/carlkidcrypto/purpleair_api/issues/581))
- chore(ci): bump carlkidcrypto/shared-workflows to ecdb36b050d7 ([#577](https://github.com/carlkidcrypto/purpleair_api/issues/577))
- chore(ci): bump carlkidcrypto/shared-workflows to f63a49428469 ([#576](https://github.com/carlkidcrypto/purpleair_api/issues/576))

#### Updates

- [changelog] Update CHANGELOG.md ([#572](https://github.com/carlkidcrypto/purpleair_api/issues/572))

---
<a name="v2026.12.10b0"></a>
## [v2026.12.10b0](https://github.com/carlkidcrypto/purpleair_api/compare/v2026.11.26...v2026.12.10b0) (2026-12-10)

### Changes

#### Bug Fixes

- fix(security): resolve 23 npm Dependabot alerts in javascript/ (tar, glob, minimatch) ([#567](https://github.com/carlkidcrypto/purpleair_api/issues/567))
- fix(ci): pin cibuildwheel-version to 4.3.5 in PyPI and TestPyPI workflows ([#554](https://github.com/carlkidcrypto/purpleair_api/issues/554))

#### Build System

- build(deps): Bump tar ([#566](https://github.com/carlkidcrypto/purpleair_api/issues/566))
- build(deps): Bump peter-evans/create-or-update-comment ([#557](https://github.com/carlkidcrypto/purpleair_api/issues/557))
- build(deps): Bump cross-spawn ([#559](https://github.com/carlkidcrypto/purpleair_api/issues/559))
- build(deps): Bump coverage in /python in the python-dependencies group ([#558](https://github.com/carlkidcrypto/purpleair_api/issues/558))

#### Documentation Updates

- docs(readme): group distribution versions, downloads, and status badges ([#547](https://github.com/carlkidcrypto/purpleair_api/issues/547))
- docs(readme): move Matter section above Tests/Documentation and keep AI disclaimer at bottom ([#545](https://github.com/carlkidcrypto/purpleair_api/issues/545))
- docs: add versioned documentation for v2026.11.26 ([#542](https://github.com/carlkidcrypto/purpleair_api/issues/542))

#### Maintenance

- chore(release): bump version to 2026.12.10b0 ([#571](https://github.com/carlkidcrypto/purpleair_api/issues/571))
- chore(ci): bump carlkidcrypto/shared-workflows to 1ab790be0b61 ([#565](https://github.com/carlkidcrypto/purpleair_api/issues/565))
- chore(ci): bump carlkidcrypto/shared-workflows pin to ccb67b7 ([#555](https://github.com/carlkidcrypto/purpleair_api/issues/555))
- chore(ci): bump carlkidcrypto/shared-workflows pin to dd52702 ([#551](https://github.com/carlkidcrypto/purpleair_api/issues/551))
- chore(ci): bump carlkidcrypto/shared-workflows to f1f9056d69ad ([#546](https://github.com/carlkidcrypto/purpleair_api/issues/546))
- chore(docs): prune superseded CalSemVer/SemVer prerelease docs in python_sphinx_build.yml and docs/ ([#544](https://github.com/carlkidcrypto/purpleair_api/issues/544))

#### Updates

- [changelog] Update CHANGELOG.md ([#541](https://github.com/carlkidcrypto/purpleair_api/issues/541))

---
<a name="v2026.11.26"></a>
## [v2026.11.26](https://github.com/carlkidcrypto/purpleair_api/compare/v2026.11.24b0...v2026.11.26) (2026-11-26)

### Changes

#### Build System

- build(deps): Bump coverage in /python in the python-dependencies group ([#539](https://github.com/carlkidcrypto/purpleair_api/issues/539))
- build(deps): Bump actions/setup-go from 7.0.0 to 7.1.0 ([#538](https://github.com/carlkidcrypto/purpleair_api/issues/538))
- build(deps): Bump peter-evans/create-or-update-comment ([#537](https://github.com/carlkidcrypto/purpleair_api/issues/537))
- build(deps): Bump actions/setup-dotnet from 6.0.0 to 6.1.0 ([#536](https://github.com/carlkidcrypto/purpleair_api/issues/536))
- build(deps): Bump chuhlomin/render-template from 1.12 to 1.13 ([#535](https://github.com/carlkidcrypto/purpleair_api/issues/535))

#### Documentation Updates

- docs: add versioned documentation for v2026.11.24b0 ([#531](https://github.com/carlkidcrypto/purpleair_api/issues/531))

#### Maintenance

- chore(release): prepare first stable production release v2026.11.26 ([#540](https://github.com/carlkidcrypto/purpleair_api/issues/540))

#### Updates

- [changelog] Update CHANGELOG.md ([#530](https://github.com/carlkidcrypto/purpleair_api/issues/530))

---
<a name="v2026.11.24b0"></a>
## [v2026.11.24b0](https://github.com/carlkidcrypto/purpleair_api/compare/v2026.11.22b0...v2026.11.24b0) (2026-11-24)

### Changes

#### Bug Fixes

- fix(ci): add missing gh-aw runtime imports for shared-workflows 22f04e2 ([#527](https://github.com/carlkidcrypto/purpleair_api/issues/527))
- fix(ci): run NuGet OIDC publish caller-side to satisfy job_workflow_ref claim ([#523](https://github.com/carlkidcrypto/purpleair_api/issues/523))

#### Documentation Updates

- docs(srs): update software requirements for caller-side PyPI and NuGet OIDC publishing ([#525](https://github.com/carlkidcrypto/purpleair_api/issues/525))
- docs(readme): add TestPyPI version badge ([#524](https://github.com/carlkidcrypto/purpleair_api/issues/524))
- docs: add versioned documentation for v2026.11.22b0 ([#521](https://github.com/carlkidcrypto/purpleair_api/issues/521))

#### Maintenance

- chore(release): prepare beta release v2026.11.24b0 ([#529](https://github.com/carlkidcrypto/purpleair_api/issues/529))
- chore(ci): bump shared-workflows to eeefdd5 ([#528](https://github.com/carlkidcrypto/purpleair_api/issues/528))

#### Updates

- [changelog] Update CHANGELOG.md ([#520](https://github.com/carlkidcrypto/purpleair_api/issues/520))

---
<a name="v2026.11.22b0"></a>
## [v2026.11.22b0](https://github.com/carlkidcrypto/purpleair_api/compare/v2026.11.19b0...v2026.11.22b0) (2026-11-22)

### Changes

#### Bug Fixes

- fix(ci): set build_and_publish_to_test_pypi environment on TestPyPI OIDC publish job ([#519](https://github.com/carlkidcrypto/purpleair_api/issues/519))

#### Documentation Updates

- docs: add versioned documentation for v2026.11.19b0 ([#511](https://github.com/carlkidcrypto/purpleair_api/issues/511))

#### Maintenance

- chore(release): prepare beta release v2026.11.22b0 ([#518](https://github.com/carlkidcrypto/purpleair_api/issues/518))
- chore(ci): bump shared-workflows to 22f04e2 and adopt caller-side PyPI OIDC publish ([#517](https://github.com/carlkidcrypto/purpleair_api/issues/517))

#### Updates

- [changelog] Update CHANGELOG.md ([#510](https://github.com/carlkidcrypto/purpleair_api/issues/510))

---
<a name="v2026.11.19b0"></a>
## [v2026.11.19b0](https://github.com/carlkidcrypto/purpleair_api/compare/v2026.11.11a2...v2026.11.19b0) (2026-11-20)

### Changes

#### Build System

- build(deps): Bump coverage in /python in the python-dependencies group ([#505](https://github.com/carlkidcrypto/purpleair_api/issues/505))
- build(deps): Bump peter-evans/create-pull-request from 8.1.2 to 8.1.3 ([#504](https://github.com/carlkidcrypto/purpleair_api/issues/504))
- build(deps): Bump coverage in /python in the python-dependencies group ([#491](https://github.com/carlkidcrypto/purpleair_api/issues/491))z
- build(deps): Bump MishaKav/pytest-coverage-comment from 1.13.0 to 1.13.1 ([#490](https://github.com/carlkidcrypto/purpleair_api/issues/490))
- build(deps): Bump peter-evans/create-pull-request from 8.1.1 to 8.1.2 ([#489](https://github.com/carlkidcrypto/purpleair_api/issues/489))
- build(deps): Bump codecov/codecov-action from 5.4.0 to 7.1.1 ([#488](https://github.com/carlkidcrypto/purpleair_api/issues/488))
- build(deps): Bump EnricoMi/publish-unit-test-result-action ([#487](https://github.com/carlkidcrypto/purpleair_api/issues/487))
- build(deps): Bump actions/setup-dotnet from 6.0.0 to 6.1.0 ([#486](https://github.com/carlkidcrypto/purpleair_api/issues/486))
- build(deps): Bump actions/setup-node from 4.0.4 to 6.4.0 ([#485](https://github.com/carlkidcrypto/purpleair_api/issues/485))

#### Documentation Updates

- docs: standardize README status badges ([#495](https://github.com/carlkidcrypto/purpleair_api/issues/495))
- docs: add versioned documentation for v2026.11.11a2 ([#483](https://github.com/carlkidcrypto/purpleair_api/issues/483))

#### Maintenance

- chore(release): prepare beta release v2026.11.19b0 ([#509](https://github.com/carlkidcrypto/purpleair_api/issues/509))
- chore(ci): adopt shared-workflows Tier 2/3 fragments, Codecov v2 helper, and SHA pins ([#507](https://github.com/carlkidcrypto/purpleair_api/issues/507))
- chore(ci): adopt shared-workflows Tier 1 actions and preflight checklist ([#506](https://github.com/carlkidcrypto/purpleair_api/issues/506))
- chore(ci): migrate npm, nuget, winget, and sphinx workflows to shared-workflows ([#500](https://github.com/carlkidcrypto/purpleair_api/issues/500))
- chore(ci): migrate PyPI and TestPyPI workflows to reusable_pypi_publish ([#499](https://github.com/carlkidcrypto/purpleair_api/issues/499))
- chore(ci): migrate verify_syntax, python_black, and copilot-setup-steps to shared-workflows ([#498](https://github.com/carlkidcrypto/purpleair_api/issues/498))
- chore(ci): bump shared-workflows SHA to 88de7dd ([#497](https://github.com/carlkidcrypto/purpleair_api/issues/497))
- chore(ci): adopt carlkidcrypto/shared-workflows ([#496](https://github.com/carlkidcrypto/purpleair_api/issues/496))
- chore(aw): recompile agentic workflows with gh-aw v1.2.2 ([#493](https://github.com/carlkidcrypto/purpleair_api/issues/493))
- chore(changelog): standardize git-chglog config, template, and workflow ([#492](https://github.com/carlkidcrypto/purpleair_api/issues/492))
- chore(docs): update changelog ([#484](https://github.com/carlkidcrypto/purpleair_api/issues/484))

---
<a name="v2026.11.11a2"></a>
## [v2026.11.11a2](https://github.com/carlkidcrypto/purpleair_api/compare/v2026.11.11a1...v2026.11.11a2) (2026-11-11)

### Changes

#### Bug Fixes

- fix(ci): link macOS wheels to system libcurl and bump to 2026.11.11a2 ([#482](https://github.com/carlkidcrypto/purpleair_api/issues/482))

#### Documentation Updates

- docs: add versioned documentation for v2026.11.11a1 ([#480](https://github.com/carlkidcrypto/purpleair_api/issues/480))

#### Maintenance

- chore(docs): update changelog ([#481](https://github.com/carlkidcrypto/purpleair_api/issues/481))

---
<a name="v2026.11.11a1"></a>
## [v2026.11.11a1](https://github.com/carlkidcrypto/purpleair_api/compare/v2026.11.11a0...v2026.11.11a1) (2026-11-11)

### Changes

#### Bug Fixes

- fix(ci): resolve npm package hard-link failure, stabilize cibuildwheel matrix, and bump to v2026.11.11a1 ([#479](https://github.com/carlkidcrypto/purpleair_api/issues/479))

#### Documentation Updates

- docs: add versioned documentation for v2026.11.11a0 ([#477](https://github.com/carlkidcrypto/purpleair_api/issues/477))

#### Maintenance

- chore(docs): update changelog ([#478](https://github.com/carlkidcrypto/purpleair_api/issues/478))

---
<a name="v2026.11.11a0"></a>
## [v2026.11.11a0](https://github.com/carlkidcrypto/purpleair_api/compare/v1.5.1...v2026.11.11a0) (2026-11-11)

### Changes

#### Bug Fixes

- fix(security): resolve minimatch vulnerability and annotate local sensor HTTP transport ([#474](https://github.com/carlkidcrypto/purpleair_api/issues/474))

#### Build System

- build(deps): Bump the python-dependencies group ([#454](https://github.com/carlkidcrypto/purpleair_api/issues/454))
- build(deps-dev): Bump jest from 29.7.0 to 30.5.2 in /javascript ([#455](https://github.com/carlkidcrypto/purpleair_api/issues/455))
- build(deps): Bump peter-evans/create-or-update-comment ([#457](https://github.com/carlkidcrypto/purpleair_api/issues/457))
- build(deps): Bump MishaKav/pytest-coverage-comment from 1.12.3 to 1.13.0 ([#458](https://github.com/carlkidcrypto/purpleair_api/issues/458))
- build(deps): Bump actions/setup-go from 5.3.0 to 7.0.0 ([#459](https://github.com/carlkidcrypto/purpleair_api/issues/459))
- build(deps): Bump tj-actions/changed-files from 45.0.3 to 47.0.6 ([#460](https://github.com/carlkidcrypto/purpleair_api/issues/460))
- build(deps): Bump actions/setup-python from 5 to 7 ([#461](https://github.com/carlkidcrypto/purpleair_api/issues/461))
- build(deps): Bump actions/upload-artifact from 4.5.0 to 7.0.2 ([#462](https://github.com/carlkidcrypto/purpleair_api/issues/462))
- build(deps): Bump actions/checkout from 4.2.2 to 7.0.1 ([#463](https://github.com/carlkidcrypto/purpleair_api/issues/463))
- build(deps): Bump codecov/codecov-action from 5.4.0 to 7.1.1 ([#464](https://github.com/carlkidcrypto/purpleair_api/issues/464))
- build(deps): Bump actions/setup-dotnet from 4.1.0 to 6.0.0 ([#465](https://github.com/carlkidcrypto/purpleair_api/issues/465))
- build(deps): Bump actions/download-artifact from 4.1.8 to 8.0.2 ([#466](https://github.com/carlkidcrypto/purpleair_api/issues/466))
- build(deps): Bump tar ([#467](https://github.com/carlkidcrypto/purpleair_api/issues/467))
- build(deps): Bump the python-dependencies group with 3 updates ([#446](https://github.com/carlkidcrypto/purpleair_api/issues/446))
- build(deps): Bump pypa/gh-action-pypi-publish from 1.14.2 to 1.14.3 ([#444](https://github.com/carlkidcrypto/purpleair_api/issues/444))
- build(deps): Bump coverage in /tests in the python-dependencies group ([#447](https://github.com/carlkidcrypto/purpleair_api/issues/447))
- build(deps): Bump sphinx ([#448](https://github.com/carlkidcrypto/purpleair_api/issues/448))

#### Code Refactoring

- refactor(agentics): rename docs continuous improvement workflow to docs_continuous_improvement.md ([#469](https://github.com/carlkidcrypto/purpleair_api/issues/469))

#### Continuous Integration

- ci: configure Codecov coverage uploads with if: always() and require_head: false ([#471](https://github.com/carlkidcrypto/purpleair_api/issues/471))
- ci: synchronize verify_syntax workflow with yamllint and actionlint validation ([#473](https://github.com/carlkidcrypto/purpleair_api/issues/473))

#### Dependency Updates

- Bump the nuget group with 3 updates ([#468](https://github.com/carlkidcrypto/purpleair_api/issues/468))

#### Documentation Updates

- docs(github): update issue templates with AI-assisted triage notices ([#472](https://github.com/carlkidcrypto/purpleair_api/issues/472))
- docs: clarify PurpleAirAPI property docstrings ([#443](https://github.com/carlkidcrypto/purpleair_api/issues/443))
- docs: add versioned documentation for v1.5.1 ([#451](https://github.com/carlkidcrypto/purpleair_api/issues/451))

#### Features

- feat(ci): port standardized multi-ecosystem distribution workflows from ezsnmp_data_logger ([#475](https://github.com/carlkidcrypto/purpleair_api/issues/475))
- feat(ci): standardize Codecov test coverage uploads and token authentication across multi-language test suites ([#470](https://github.com/carlkidcrypto/purpleair_api/issues/470))
- feat(swig): revive multi-language C++ SWIG bindings for Python, JavaScript, C#, and Go ([#441](https://github.com/carlkidcrypto/purpleair_api/issues/441))

#### Maintenance

- chore(release): prepare release v2026.11.11a0 across multi-language manifests ([#476](https://github.com/carlkidcrypto/purpleair_api/issues/476))
- chore(release): adopt SemVer-compliant CalVer versioning scheme (2026.11.3a0) ([#453](https://github.com/carlkidcrypto/purpleair_api/issues/453))
- chore(docs): update changelog ([#452](https://github.com/carlkidcrypto/purpleair_api/issues/452))

---
<a name="v1.5.1"></a>
## [v1.5.1](https://github.com/carlkidcrypto/purpleair_api/compare/v1.5.1a1...v1.5.1) (2026-11-02)

### Changes

#### Bug Fixes

- fix(aw): allow all tools, add go network preset, and ignore restored skills ([#440](https://github.com/carlkidcrypto/purpleair_api/issues/440))

#### Build System

- build(deps): Bump black ([#434](https://github.com/carlkidcrypto/purpleair_api/issues/434))
- build(deps): Bump carlkidcrypto/os-specific-runner from 2.3.1 to 2.4.0 ([#433](https://github.com/carlkidcrypto/purpleair_api/issues/433))
- build(deps): Bump the python-dependencies group across 1 directory with 2 updates ([#431](https://github.com/carlkidcrypto/purpleair_api/issues/431))

#### Continuous Integration

- ci(aw): report noop runs to tracking issue and give coverage workflows Codecov data ([#435](https://github.com/carlkidcrypto/purpleair_api/issues/435))

#### Documentation Updates

- docs: add software requirements specification under sphinx docs ([#414](https://github.com/carlkidcrypto/purpleair_api/issues/414))

#### Features

- feat: migrate release scripts to standardized release_tools ([#437](https://github.com/carlkidcrypto/purpleair_api/issues/437))
- feat: enhance documentation SEO with metadata, OpenGraph, JSON-LD, and overview ([#432](https://github.com/carlkidcrypto/purpleair_api/issues/432))
- feat: use model alias sonnet across all gh-aw workflows ([#429](https://github.com/carlkidcrypto/purpleair_api/issues/429))
- feat: Migrate gh-aw workflows from claude-sonnet-5 to gpt-6.1-sol ([#422](https://github.com/carlkidcrypto/purpleair_api/issues/422))
- feat(docs): add Sphinx landing page, backfill versioned releases, and automate release docs CI ([#413](https://github.com/carlkidcrypto/purpleair_api/issues/413))

#### Maintenance

- chore(release): bump version to 1.5.1 and sync supported Python versions ([#450](https://github.com/carlkidcrypto/purpleair_api/issues/450))
- chore(sonar): exclude docs from sonarqube analysis and duplication checks ([#439](https://github.com/carlkidcrypto/purpleair_api/issues/439))
- chore(github): sync issue templates with ezsnmp conventions ([#436](https://github.com/carlkidcrypto/purpleair_api/issues/436))
- chore(deps): update Dependabot schedule to weekly ([#430](https://github.com/carlkidcrypto/purpleair_api/issues/430))

---
<a name="v1.5.1a1"></a>
## [v1.5.1a1](https://github.com/carlkidcrypto/purpleair_api/compare/v1.5.1a0...v1.5.1a1) (2026-09-29)

### Changes

#### Bug Fixes

- fix(local-api): isolate per-sensor network errors in request_local_sensor_data ([#408](https://github.com/carlkidcrypto/purpleair_api/issues/408))

---
<a name="v1.5.1a0"></a>
## [v1.5.1a0](https://github.com/carlkidcrypto/purpleair_api/compare/v1.5.0...v1.5.1a0) (2026-09-25)

### Changes

#### Bug Fixes

- fix(ci): invoke pypa publish directly and extract build-distribution action ([#402](https://github.com/carlkidcrypto/purpleair_api/issues/402))
- fix(ci): scope verify_syntax push to main to avoid duplicate concurrent runs on PRs ([#401](https://github.com/carlkidcrypto/purpleair_api/issues/401))

#### Build System

- build(deps-dev): Update setuptools requirement ([#400](https://github.com/carlkidcrypto/purpleair_api/issues/400))
- build(deps): Bump codecov/codecov-action from 7.0.0 to 7.1.1 ([#391](https://github.com/carlkidcrypto/purpleair_api/issues/391))
- build(deps): Bump coverage in /tests in the python-dependencies group ([#394](https://github.com/carlkidcrypto/purpleair_api/issues/394))
- build(deps): Bump coverage in the python-dependencies group ([#395](https://github.com/carlkidcrypto/purpleair_api/issues/395))
- build(deps): Bump coverage from 7.15.4 to 7.16.0 ([#377](https://github.com/carlkidcrypto/purpleair_api/issues/377))
- build(deps): Bump coverage from 7.15.4 to 7.16.0 in /tests ([#378](https://github.com/carlkidcrypto/purpleair_api/issues/378))
- build(deps): Bump coverage from 7.15.3 to 7.15.4 ([#366](https://github.com/carlkidcrypto/purpleair_api/issues/366))
- build(deps): Bump coverage from 7.15.3 to 7.15.4 in /tests ([#367](https://github.com/carlkidcrypto/purpleair_api/issues/367))

#### Documentation Updates

- docs: fix incorrect AQI example and stale comment in Matter converter ([#386](https://github.com/carlkidcrypto/purpleair_api/issues/386))
- docs: fix incorrect example output and RST list-table indentation ([#385](https://github.com/carlkidcrypto/purpleair_api/issues/385))
- docs: fix smart-quote typo in HOWTOAI.rst ([#369](https://github.com/carlkidcrypto/purpleair_api/issues/369))

#### Feature

- Feature/gh aw compile ([#384](https://github.com/carlkidcrypto/purpleair_api/issues/384))

#### Features

- feat(ci): backport workflow optimizations, AIC limits, and helper scripts from ezsnmp ([#393](https://github.com/carlkidcrypto/purpleair_api/issues/393))

#### Maintenance

- chore(release): prep 1.5.1a0 release & extract common publish action ([#396](https://github.com/carlkidcrypto/purpleair_api/issues/396))
- chore(docs): update changelog ([#371](https://github.com/carlkidcrypto/purpleair_api/issues/371))
- chore(docs): update changelog ([#368](https://github.com/carlkidcrypto/purpleair_api/issues/368))

---
<a name="v1.5.0"></a>
## [v1.5.0](https://github.com/carlkidcrypto/purpleair_api/compare/v1.5.0a2...v1.5.0) (2026-08-10)

### Changes

#### Build System

- build(deps): Bump coverage from 7.15.2 to 7.15.3 in /tests ([#361](https://github.com/carlkidcrypto/purpleair_api/issues/361))
- build(deps): Bump coverage from 7.15.2 to 7.15.3 ([#360](https://github.com/carlkidcrypto/purpleair_api/issues/360))

#### Documentation Updates

- docs: fix incorrect pip package name in install instructions ([#362](https://github.com/carlkidcrypto/purpleair_api/issues/362))
- docs: fix RST table formatting, stray typo, and missing EOF newline ([#357](https://github.com/carlkidcrypto/purpleair_api/issues/357))

#### Feature

- Feature/prep next release ([#364](https://github.com/carlkidcrypto/purpleair_api/issues/364))

#### Maintenance

- chore(docs): update changelog ([#363](https://github.com/carlkidcrypto/purpleair_api/issues/363))

---
<a name="v1.5.0a2"></a>
## [v1.5.0a2](https://github.com/carlkidcrypto/purpleair_api/compare/v1.5.0a1...v1.5.0a2) (2026-08-01)

### Changes

#### Additions

- Add open-pull-requests-limit to Dependabot config ([#322](https://github.com/carlkidcrypto/purpleair_api/issues/322))

#### Bug Fixes

- Fix: add copilot-requests permission to all agentic workflows and re-compile ([#321](https://github.com/carlkidcrypto/purpleair_api/issues/321))

#### Build System

- build(deps): Bump pypa/gh-action-pypi-publish from 1.14.0 to 1.14.2 ([#346](https://github.com/carlkidcrypto/purpleair_api/issues/346))
- build(deps): Bump actions/checkout from 7.0.0 to 7.0.1 ([#338](https://github.com/carlkidcrypto/purpleair_api/issues/338))
- build(deps): Bump actions/setup-python from 6.3.0 to 7.0.0 ([#337](https://github.com/carlkidcrypto/purpleair_api/issues/337))
- build(deps): Bump coverage from 7.15.0 to 7.15.2 in /tests ([#332](https://github.com/carlkidcrypto/purpleair_api/issues/332))
- build(deps): Bump coverage from 7.15.0 to 7.15.2 ([#331](https://github.com/carlkidcrypto/purpleair_api/issues/331))
- build(deps): Bump actions/setup-python from 6.2.0 to 6.3.0 ([#299](https://github.com/carlkidcrypto/purpleair_api/issues/299))
- build(deps): Bump coverage from 7.14.2 to 7.15.0 ([#313](https://github.com/carlkidcrypto/purpleair_api/issues/313))
- build(deps): Bump github/gh-aw-actions/setup from 0.77.5 to 0.81.4 ([#302](https://github.com/carlkidcrypto/purpleair_api/issues/302))
- build(deps): Bump coverage from 7.14.1 to 7.14.2 ([#297](https://github.com/carlkidcrypto/purpleair_api/issues/297))
- build(deps): Bump codecov/codecov-action from 6.0.1 to 7.0.0 ([#287](https://github.com/carlkidcrypto/purpleair_api/issues/287))
- build(deps): Bump actions/checkout from 6.0.2 to 7.0.0 ([#295](https://github.com/carlkidcrypto/purpleair_api/issues/295))
- build(deps): Bump carlkidcrypto/os-specific-runner from 2.3.0 to 2.3.1 ([#296](https://github.com/carlkidcrypto/purpleair_api/issues/296))

#### Bulk

- Bulk update engine config for [aw] issues ([#284](https://github.com/carlkidcrypto/purpleair_api/issues/284))

#### Documentation Updates

- docs: fix typos, grammar, and inaccurate docstrings ([#350](https://github.com/carlkidcrypto/purpleair_api/issues/350))
- docs: fix docstring typos and type errors in core modules ([#330](https://github.com/carlkidcrypto/purpleair_api/issues/330))
- docs: fix module docstrings and add missing __init__ docstrings ([#325](https://github.com/carlkidcrypto/purpleair_api/issues/325))
- docs: fix deprecated install command and add missing __init__ docstrings ([#300](https://github.com/carlkidcrypto/purpleair_api/issues/300))
- docs: fix typos, broken RST syntax, and incorrect code examples ([#294](https://github.com/carlkidcrypto/purpleair_api/issues/294))
- docs: fix incorrect parameter names in code examples and improve docstrings ([#291](https://github.com/carlkidcrypto/purpleair_api/issues/291))

#### Feature

- Feature/update gh aw ([#352](https://github.com/carlkidcrypto/purpleair_api/issues/352))

#### Stop

- Stop Coverage Autofix from opening failure issues on infrastructure-driven incomplete runs ([#351](https://github.com/carlkidcrypto/purpleair_api/issues/351))

#### Tests

- tests: add coverage for EpaAqiCalculator.pm25_to_aqi USG and Hazardous breakpoints ([#292](https://github.com/carlkidcrypto/purpleair_api/issues/292))

#### Tests

- test: add coverage for uncovered branches in PurpleAirMatterConverter ([#289](https://github.com/carlkidcrypto/purpleair_api/issues/289)),

---
<a name="v1.5.0a1"></a>
## [v1.5.0a1](https://github.com/carlkidcrypto/purpleair_api/compare/v1.5.0a0...v1.5.0a1) (2026-06-02)

### Changes

#### Additions

- [coverage-autofix] Add targeted tests for uncovered branches ([#235](https://github.com/carlkidcrypto/purpleair_api/issues/235))

#### Bug Fixes

- fix: README RST underline and bump version to 1.5.0a1 ([#269](https://github.com/carlkidcrypto/purpleair_api/issues/269))
- fix: recompile remaining agentic workflows to resolve engine failures ([#277](https://github.com/carlkidcrypto/purpleair_api/issues/277))
- fix: recompile agentic workflows to resolve engine failure ([#275](https://github.com/carlkidcrypto/purpleair_api/issues/275))
- fix: update PurpleAir API Watcher schedule and fix temporary file pat… ([#274](https://github.com/carlkidcrypto/purpleair_api/issues/274))

#### Bug Fixes

- [docs-improvement] Fix typos, incorrect test commands, and add missing return docstrings ([#236](https://github.com/carlkidcrypto/purpleair_api/issues/236))

#### Build System

- build(deps): Bump actions/checkout from 6.0.2 to 6.0.3 ([#276](https://github.com/carlkidcrypto/purpleair_api/issues/276))
- build(deps): Bump github/gh-aw-actions from 0.76.1 to 0.77.1 ([#268](https://github.com/carlkidcrypto/purpleair_api/issues/268))

---
<a name="v1.5.0a0"></a>
## [v1.5.0a0](https://github.com/carlkidcrypto/purpleair_api/compare/v1.4.1...v1.5.0a0) (2026-05-27)

### Changes

#### Additions

- [coverage-autofix] Add targeted tests for uncovered code paths ([#224](https://github.com/carlkidcrypto/purpleair_api/issues/224))

#### Dependency Updates

- Bump github/gh-aw-actions from 0.75.4 to 0.76.1 ([#263](https://github.com/carlkidcrypto/purpleair_api/issues/263))
- Bump coverage from 7.14.0 to 7.14.1 ([#266](https://github.com/carlkidcrypto/purpleair_api/issues/266))
- Bump github/gh-aw-actions from 0.74.2 to 0.75.4 ([#261](https://github.com/carlkidcrypto/purpleair_api/issues/261))
- Bump codecov/codecov-action from 6.0.0 to 6.0.1 ([#253](https://github.com/carlkidcrypto/purpleair_api/issues/253))
- Bump psf/black from 26.3.1 to 26.5.1 ([#254](https://github.com/carlkidcrypto/purpleair_api/issues/254))
- Bump black from 26.3.1 to 26.5.1 ([#256](https://github.com/carlkidcrypto/purpleair_api/issues/256))
- Bump coverage from 7.13.5 to 7.14.0 ([#248](https://github.com/carlkidcrypto/purpleair_api/issues/248))
- Bump github/gh-aw-actions from 0.71.3 to 0.74.2 ([#251](https://github.com/carlkidcrypto/purpleair_api/issues/251))
- Bump actions/checkout from 4.2.2 to 6.0.2 ([#237](https://github.com/carlkidcrypto/purpleair_api/issues/237))
- Bump tj-actions/changed-files from 45.0.3 to 47.0.6 ([#238](https://github.com/carlkidcrypto/purpleair_api/issues/238))
- Bump carlkidcrypto/os-specific-runner from 2.1.1 to 2.3.0 ([#239](https://github.com/carlkidcrypto/purpleair_api/issues/239))
- Bump github/gh-aw-actions from 0.68.1 to 0.71.3 ([#240](https://github.com/carlkidcrypto/purpleair_api/issues/240))
- Bump actions/upload-artifact from 4.5.0 to 7.0.1 ([#229](https://github.com/carlkidcrypto/purpleair_api/issues/229))
- Bump codecov/codecov-action from 5.5.1 to 6.0.0 ([#230](https://github.com/carlkidcrypto/purpleair_api/issues/230))
- Bump actions/setup-python from 5.3.0 to 6.2.0 ([#231](https://github.com/carlkidcrypto/purpleair_api/issues/231))
- Bump psf/black from 25.9.0 to 26.3.1 ([#232](https://github.com/carlkidcrypto/purpleair_api/issues/232))
- Bump pypa/gh-action-pypi-publish from 1.13.0 to 1.14.0 ([#233](https://github.com/carlkidcrypto/purpleair_api/issues/233))

#### Documentation Updates

- docs: fix broken purpleair_api.matter import in PurpleAirMatterConverter.rst ([#264](https://github.com/carlkidcrypto/purpleair_api/issues/264))
- [docs-improvement] docs: fix version references, missing docstring param, and return type clarity ([#225](https://github.com/carlkidcrypto/purpleair_api/issues/225))

#### Features

- feat(matter): add Matter 1.5.1 device type converter ([#262](https://github.com/carlkidcrypto/purpleair_api/issues/262)),
- feat: add Python Version Watcher agentic workflow ([#241](https://github.com/carlkidcrypto/purpleair_api/issues/241))

#### Maintenance

- chore(docs): update changelog ([#223](https://github.com/carlkidcrypto/purpleair_api/issues/223))

#### Sphinx

- sphinx: fix RST table column widths and duplicate object warnings ([#265](https://github.com/carlkidcrypto/purpleair_api/issues/265))

---
<a name="v1.4.1"></a>
## [v1.4.1](https://github.com/carlkidcrypto/purpleair_api/compare/v1.4.1a0...v1.4.1) (2026-04-24)

### Changes

#### Additions

- [coverage-autofix] Add missing test coverage for constants, error class, and uncovered branches ([#219](https://github.com/carlkidcrypto/purpleair_api/issues/219))

#### Documentation Updates

- docs: fix inaccurate type hint, theme name, and docstring improvements ([#220](https://github.com/carlkidcrypto/purpleair_api/issues/220))

#### Maintenance

- chore: bump version from 1.4.1a0 to 1.4.1 ([#222](https://github.com/carlkidcrypto/purpleair_api/issues/222))
- chore(docs): update changelog ([#221](https://github.com/carlkidcrypto/purpleair_api/issues/221))

---
<a name="v1.4.1a0"></a>
## [v1.4.1a0](https://github.com/carlkidcrypto/purpleair_api/compare/v1.4.0...v1.4.1a0) (2026-04-22)

### Changes

#### Additions

- [coverage-autofix] Add missing test coverage for uncovered branches ([#217](https://github.com/carlkidcrypto/purpleair_api/issues/217))

#### Bring

- [coverage-autofix] Bring PurpleAirAPIHelpers to 100% line coverage ([#206](https://github.com/carlkidcrypto/purpleair_api/issues/206))

#### Bug Fixes

- fix: remove spurious modified_since key in request_sensor_historic_data; add coverage tests ([#216](https://github.com/carlkidcrypto/purpleair_api/issues/216))
- fix: add network/tools config to docs continuous improvement agentic workflow ([#207](https://github.com/carlkidcrypto/purpleair_api/issues/207))
- fix: use README.rst for PyPI long description ([#201](https://github.com/carlkidcrypto/purpleair_api/issues/201))

#### Bug Fixes

- [docs-improvement] Fix typos, stale config, and misleading docstrings ([#215](https://github.com/carlkidcrypto/purpleair_api/issues/215))
- Fix: Upgrade agentic workflows from gh-aw v0.67.4 to v0.68.1 ([#209](https://github.com/carlkidcrypto/purpleair_api/issues/209))

#### Compile

- Compile agentic workflow markdown files to GitHub Actions YAML (gh-aw) ([#203](https://github.com/carlkidcrypto/purpleair_api/issues/203))

#### Dependency Updates

- Bump version to 1.4.1a0 and add PurpleAir API watcher workflow ([#218](https://github.com/carlkidcrypto/purpleair_api/issues/218))
- Bump coverage from 7.13.4 to 7.13.5 ([#200](https://github.com/carlkidcrypto/purpleair_api/issues/200))
- Bump black from 26.1.0 to 26.3.1 ([#198](https://github.com/carlkidcrypto/purpleair_api/issues/198))

#### Documentation Updates

- docs: fix typos, grammar, and misleading docstrings ([#214](https://github.com/carlkidcrypto/purpleair_api/issues/214))

#### Maintenance

- chore: add agentic workflow md files adapted for purpleair_api ([#202](https://github.com/carlkidcrypto/purpleair_api/issues/202))

#### Updates

- Update Buy Me a Coffee username in FUNDING.yml ([#199](https://github.com/carlkidcrypto/purpleair_api/issues/199))

---
<a name="v1.4.0"></a>
## [v1.4.0](https://github.com/carlkidcrypto/purpleair_api/compare/v1.4.0a1...v1.4.0) (2026-03-01)

### Changes

#### Bug Fixes

- Fix CI test dependency pinning to resolve macOS/Windows requests_mock failures ([#195](https://github.com/carlkidcrypto/purpleair_api/issues/195))
- Fix trusted publishing by adding environment to PyPI workflows ([#178](https://github.com/carlkidcrypto/purpleair_api/issues/178))

#### Dependency Updates

- Bump version to 1.4.0.a2 and expand package keywords ([#193](https://github.com/carlkidcrypto/purpleair_api/issues/193))
- Bump coverage from 7.13.2 to 7.13.4 ([#191](https://github.com/carlkidcrypto/purpleair_api/issues/191))
- Bump coverage from 7.13.1 to 7.13.2 ([#189](https://github.com/carlkidcrypto/purpleair_api/issues/189))
- Bump black from 25.12.0 to 26.1.0 ([#188](https://github.com/carlkidcrypto/purpleair_api/issues/188))
- Bump furo from 2025.9.25 to 2025.12.19 ([#187](https://github.com/carlkidcrypto/purpleair_api/issues/187))
- Bump black from 25.11.0 to 25.12.0 ([#181](https://github.com/carlkidcrypto/purpleair_api/issues/181))
- Bump furo from 2025.9.25 to 2025.12.19 ([#183](https://github.com/carlkidcrypto/purpleair_api/issues/183))
- Bump coverage from 7.12.0 to 7.13.1 ([#184](https://github.com/carlkidcrypto/purpleair_api/issues/184))
- Bump sphinx from 9.0.0 to 9.1.0 ([#185](https://github.com/carlkidcrypto/purpleair_api/issues/185))

#### Prepare

- Prepare stable 1.4.0 release: version bump and docs update ([#194](https://github.com/carlkidcrypto/purpleair_api/issues/194))

---
<a name="v1.4.0a1"></a>
## [v1.4.0a1](https://github.com/carlkidcrypto/purpleair_api/compare/v1.3.1...v1.4.0a1) (2025-12-01)

### Changes

#### Achieve

- Achieve 99% test coverage and improve test quality ([#164](https://github.com/carlkidcrypto/purpleair_api/issues/164))

#### Additions

- Add agent role documentation for workflows, docs, and tests ([#163](https://github.com/carlkidcrypto/purpleair_api/issues/163))

#### Bug Fixes

- Fix PyPI trusted publishing workflow ([#176](https://github.com/carlkidcrypto/purpleair_api/issues/176))

#### Copilot

- Copilot/update workflow security ([#167](https://github.com/carlkidcrypto/purpleair_api/issues/167))

#### Dependency Updates

- Bump sphinx from 8.2.3 to 9.0.0 ([#177](https://github.com/carlkidcrypto/purpleair_api/issues/177))
- Bump coverage from 7.11.0 to 7.12.0 ([#162](https://github.com/carlkidcrypto/purpleair_api/issues/162))
- Bump black from 25.9.0 to 25.11.0 ([#160](https://github.com/carlkidcrypto/purpleair_api/issues/160))

#### Drop

- Drop Python 3.9 support, add Python 3.14 support ([#169](https://github.com/carlkidcrypto/purpleair_api/issues/169))

#### Enhancements

- Enhance documentation with comprehensive README.rst files and improved Sphinx content ([#165](https://github.com/carlkidcrypto/purpleair_api/issues/165))

#### Feature

- Feature/agents ([#168](https://github.com/carlkidcrypto/purpleair_api/issues/168))

#### Implement

- Implement hash-based SHA pinning for GitHub Actions ([#166](https://github.com/carlkidcrypto/purpleair_api/issues/166))

#### Updates

- Update templates and AI usage guide for purpleair_api
- Update To Support PurpleAir API v1.2.0 and Bump Version to 1.4.0.a1 ([#171](https://github.com/carlkidcrypto/purpleair_api/issues/171))

---
<a name="v1.3.1"></a>
## [v1.3.1](https://github.com/carlkidcrypto/purpleair_api/compare/v1.3.0...v1.3.1) (2025-10-28)

### Changes

#### Dependency Updates

- Bump coverage from 7.10.7 to 7.11.0 ([#147](https://github.com/carlkidcrypto/purpleair_api/issues/147))
- Bump black from 25.1.0 to 25.9.0 ([#145](https://github.com/carlkidcrypto/purpleair_api/issues/145))
- Bump coverage from 7.10.1 to 7.10.7 ([#146](https://github.com/carlkidcrypto/purpleair_api/issues/146))
- Bump coverage from 7.8.0 to 7.10.1 ([#139](https://github.com/carlkidcrypto/purpleair_api/issues/139))
- Bump coverage from 7.6.12 to 7.8.0 ([#132](https://github.com/carlkidcrypto/purpleair_api/issues/132))
- Bump sphinx from 8.2.0 to 8.2.3 ([#129](https://github.com/carlkidcrypto/purpleair_api/issues/129))
- Bump coverage from 7.6.10 to 7.6.12 ([#126](https://github.com/carlkidcrypto/purpleair_api/issues/126))
- Bump black from 24.10.0 to 25.1.0 ([#124](https://github.com/carlkidcrypto/purpleair_api/issues/124))
- Bump sphinx from 8.1.3 to 8.2.0 ([#127](https://github.com/carlkidcrypto/purpleair_api/issues/127))

#### Hotfixes

- Hotfix/test py pi workflow ([#156](https://github.com/carlkidcrypto/purpleair_api/issues/156))

#### Potential

- Potential fix for code scanning alert no. 10: Clear-text logging of sensitive information ([#154](https://github.com/carlkidcrypto/purpleair_api/issues/154))
- Potential fix for code scanning alert no. 8: Workflow does not contain permissions ([#153](https://github.com/carlkidcrypto/purpleair_api/issues/153))
- Potential fix for code scanning alert no. 4: Workflow does not contain permissions ([#152](https://github.com/carlkidcrypto/purpleair_api/issues/152))
- Potential fix for code scanning alert no. 3: Workflow does not contain permissions ([#151](https://github.com/carlkidcrypto/purpleair_api/issues/151))
- Potential fix for code scanning alert no. 2: Workflow does not contain permissions ([#150](https://github.com/carlkidcrypto/purpleair_api/issues/150))

#### PyPi

- PyPi Workflows ([#157](https://github.com/carlkidcrypto/purpleair_api/issues/157))

#### Updates

- Update sphinx_build.yml ([#149](https://github.com/carlkidcrypto/purpleair_api/issues/149))
- Update changed-files action to version 46.0.1 ([#148](https://github.com/carlkidcrypto/purpleair_api/issues/148))

#### V1

- V1.3.1 ([#155](https://github.com/carlkidcrypto/purpleair_api/issues/155))

---
<a name="v1.3.0"></a>
## [v1.3.0](https://github.com/carlkidcrypto/purpleair_api/compare/v1.2.0...v1.3.0) (2025-01-08)

### Changes

#### Dependency Updates

- Bump coverage from 7.6.9 to 7.6.10 ([#121](https://github.com/carlkidcrypto/purpleair_api/issues/121))
- Bump coverage from 7.6.7 to 7.6.9 ([#119](https://github.com/carlkidcrypto/purpleair_api/issues/119))
- Bump tj-actions/changed-files from 45.0.4 to 45.0.5 ([#120](https://github.com/carlkidcrypto/purpleair_api/issues/120))
- Bump coverage from 7.6.4 to 7.6.7 ([#117](https://github.com/carlkidcrypto/purpleair_api/issues/117))
- Bump codecov/codecov-action from 4 to 5 ([#115](https://github.com/carlkidcrypto/purpleair_api/issues/115))
- Bump sphinx-rtd-theme from 3.0.1 to 3.0.2 ([#114](https://github.com/carlkidcrypto/purpleair_api/issues/114))
- Bump tj-actions/changed-files from 45.0.3 to 45.0.4 ([#113](https://github.com/carlkidcrypto/purpleair_api/issues/113))
- Bump sphinx from 8.0.2 to 8.1.3 ([#111](https://github.com/carlkidcrypto/purpleair_api/issues/111))
- Bump coverage from 7.6.2 to 7.6.4 ([#112](https://github.com/carlkidcrypto/purpleair_api/issues/112))
- Bump coverage from 7.6.1 to 7.6.2 ([#107](https://github.com/carlkidcrypto/purpleair_api/issues/107))
- Bump psf/black from 24.8.0 to 24.10.0 ([#106](https://github.com/carlkidcrypto/purpleair_api/issues/106))
- Bump black from 24.8.0 to 24.10.0 ([#105](https://github.com/carlkidcrypto/purpleair_api/issues/105))
- Bump carlkidcrypto/os-specific-runner from 2.1.0 to 2.1.1 ([#101](https://github.com/carlkidcrypto/purpleair_api/issues/101))
- Bump sphinx-rtd-theme from 3.0.0 to 3.0.1 ([#108](https://github.com/carlkidcrypto/purpleair_api/issues/108))
- Bump sphinx-rtd-theme from 3.0.0rc4 to 3.0.0 ([#104](https://github.com/carlkidcrypto/purpleair_api/issues/104))
- Bump tj-actions/changed-files from 45.0.2 to 45.0.3 ([#103](https://github.com/carlkidcrypto/purpleair_api/issues/103))
- Bump sphinx-rtd-theme from 3.0.0rc3 to 3.0.0rc4 ([#102](https://github.com/carlkidcrypto/purpleair_api/issues/102))

#### Feature

- Feature/py versions ([#122](https://github.com/carlkidcrypto/purpleair_api/issues/122))

---
<a name="v1.2.0"></a>
## [v1.2.0](https://github.com/carlkidcrypto/purpleair_api/compare/v1.2.0a2...v1.2.0) (2024-09-26)

### Changes

#### Dependency Updates

- Bump sphinx-rtd-theme from 3.0.0rc2 to 3.0.0rc3 ([#99](https://github.com/carlkidcrypto/purpleair_api/issues/99))

#### Prep

- Prep for 1.2.0 ([#100](https://github.com/carlkidcrypto/purpleair_api/issues/100))

---
<a name="v1.2.0a2"></a>
## [v1.2.0a2](https://github.com/carlkidcrypto/purpleair_api/compare/v1.2.0a1...v1.2.0a2) (2024-09-24)

### Changes

#### Dependency Updates

- Bump sphinx-rtd-theme from 3.0.0rc1 to 3.0.0rc2 ([#97](https://github.com/carlkidcrypto/purpleair_api/issues/97))

#### Error

- Error code 402 ([#98](https://github.com/carlkidcrypto/purpleair_api/issues/98))

#### Tests

- test pypi workflow ([#96](https://github.com/carlkidcrypto/purpleair_api/issues/96))

---
<a name="v1.2.0a1"></a>
## [v1.2.0a1](https://github.com/carlkidcrypto/purpleair_api/compare/v1.1.4...v1.2.0a1) (2024-09-19)

### Changes

#### 75

- 75 add new api endpoints ([#95](https://github.com/carlkidcrypto/purpleair_api/issues/95))

#### Dependency Updates

- Bump tj-actions/changed-files from 45.0.1 to 45.0.2 ([#94](https://github.com/carlkidcrypto/purpleair_api/issues/94))
- Bump tj-actions/changed-files from 45.0.0 to 45.0.1 ([#93](https://github.com/carlkidcrypto/purpleair_api/issues/93))
- Bump tj-actions/changed-files from 44.5.7 to 45.0.0 ([#92](https://github.com/carlkidcrypto/purpleair_api/issues/92))
- Bump sphinx from 7.4.7 to 8.0.2 ([#88](https://github.com/carlkidcrypto/purpleair_api/issues/88))
- Bump psf/black from 24.4.2 to 24.8.0 ([#90](https://github.com/carlkidcrypto/purpleair_api/issues/90))
- Bump coverage from 7.6.0 to 7.6.1 ([#91](https://github.com/carlkidcrypto/purpleair_api/issues/91))
- Bump tj-actions/changed-files from 44.5.6 to 44.5.7 ([#89](https://github.com/carlkidcrypto/purpleair_api/issues/89))
- Bump sphinx from 7.4.6 to 7.4.7 ([#87](https://github.com/carlkidcrypto/purpleair_api/issues/87))
- Bump tj-actions/changed-files from 44.5.5 to 44.5.6 ([#86](https://github.com/carlkidcrypto/purpleair_api/issues/86))
- Bump sphinx from 7.4.4 to 7.4.6 ([#85](https://github.com/carlkidcrypto/purpleair_api/issues/85))
- Bump coverage from 7.5.4 to 7.6.0 ([#81](https://github.com/carlkidcrypto/purpleair_api/issues/81))
- Bump sphinx from 7.3.7 to 7.4.4 ([#83](https://github.com/carlkidcrypto/purpleair_api/issues/83))
- Bump tj-actions/changed-files from 44.5.4 to 44.5.5 ([#80](https://github.com/carlkidcrypto/purpleair_api/issues/80))
- Bump tj-actions/changed-files from 44.5.1 to 44.5.4 ([#78](https://github.com/carlkidcrypto/purpleair_api/issues/78))
- Bump coverage from 7.5.3 to 7.5.4 ([#79](https://github.com/carlkidcrypto/purpleair_api/issues/79))
- Bump coverage from 7.5.1 to 7.5.3 ([#74](https://github.com/carlkidcrypto/purpleair_api/issues/74))
- Bump tj-actions/changed-files from 44.5.0 to 44.5.1 ([#72](https://github.com/carlkidcrypto/purpleair_api/issues/72))
- Bump tj-actions/changed-files from 44.3.0 to 44.4.0 ([#70](https://github.com/carlkidcrypto/purpleair_api/issues/70))
- Bump coverage from 7.5.0 to 7.5.1 ([#68](https://github.com/carlkidcrypto/purpleair_api/issues/68))
- Bump carlkidcrypto/os-specific-runner from 2.0.0 to 2.1.0 ([#69](https://github.com/carlkidcrypto/purpleair_api/issues/69))
- Bump coverage from 7.4.4 to 7.5.0 ([#65](https://github.com/carlkidcrypto/purpleair_api/issues/65))
- Bump psf/black from 24.4.0 to 24.4.2 ([#67](https://github.com/carlkidcrypto/purpleair_api/issues/67))
- Bump tj-actions/changed-files from 44.1.0 to 44.3.0 ([#64](https://github.com/carlkidcrypto/purpleair_api/issues/64))
- Bump sphinx from 7.3.6 to 7.3.7 ([#63](https://github.com/carlkidcrypto/purpleair_api/issues/63))
- Bump tj-actions/changed-files from 44.0.1 to 44.1.0 ([#62](https://github.com/carlkidcrypto/purpleair_api/issues/62))
- Bump sphinx from 7.3.5 to 7.3.6 ([#61](https://github.com/carlkidcrypto/purpleair_api/issues/61))
- Bump sphinx from 7.2.6 to 7.3.5 ([#60](https://github.com/carlkidcrypto/purpleair_api/issues/60))
- Bump psf/black from 24.3.0 to 24.4.0 ([#59](https://github.com/carlkidcrypto/purpleair_api/issues/59))
- Bump tj-actions/changed-files from 44.0.0 to 44.0.1 ([#58](https://github.com/carlkidcrypto/purpleair_api/issues/58))
- Bump requests-mock from 1.11.0 to 1.12.1 ([#57](https://github.com/carlkidcrypto/purpleair_api/issues/57))
- Bump tj-actions/changed-files from 43.0.1 to 44.0.0 ([#55](https://github.com/carlkidcrypto/purpleair_api/issues/55))
- Bump psf/black from 24.2.0 to 24.3.0 ([#53](https://github.com/carlkidcrypto/purpleair_api/issues/53))
- Bump tj-actions/changed-files from 43.0.0 to 43.0.1 ([#54](https://github.com/carlkidcrypto/purpleair_api/issues/54))
- Bump coverage from 7.4.3 to 7.4.4 ([#52](https://github.com/carlkidcrypto/purpleair_api/issues/52))
- Bump tj-actions/changed-files from 42.1.0 to 43.0.0 ([#51](https://github.com/carlkidcrypto/purpleair_api/issues/51))
- Bump tj-actions/changed-files from 42.0.7 to 42.1.0 ([#50](https://github.com/carlkidcrypto/purpleair_api/issues/50))
- Bump tj-actions/changed-files from 42.0.6 to 42.0.7 ([#49](https://github.com/carlkidcrypto/purpleair_api/issues/49))
- Bump tj-actions/changed-files from 42.0.5 to 42.0.6 ([#48](https://github.com/carlkidcrypto/purpleair_api/issues/48))
- Bump tj-actions/changed-files from 42.0.4 to 42.0.5 ([#46](https://github.com/carlkidcrypto/purpleair_api/issues/46))
- Bump coverage from 7.4.2 to 7.4.3 ([#47](https://github.com/carlkidcrypto/purpleair_api/issues/47))

---
<a name="v1.1.4"></a>
## [v1.1.4](https://github.com/carlkidcrypto/purpleair_api/compare/v1.1.3...v1.1.4) (2024-02-21)

### Changes

#### Dependency Updates

- Bump ([#45](https://github.com/carlkidcrypto/purpleair_api/issues/45))
- Bump coverage from 7.4.1 to 7.4.2 ([#44](https://github.com/carlkidcrypto/purpleair_api/issues/44))
- Bump tj-actions/changed-files from 42.0.2 to 42.0.4 ([#43](https://github.com/carlkidcrypto/purpleair_api/issues/43))
- Bump psf/black from 24.1.1 to 24.2.0 ([#42](https://github.com/carlkidcrypto/purpleair_api/issues/42))
- Bump codecov/codecov-action from 3 to 4 ([#41](https://github.com/carlkidcrypto/purpleair_api/issues/41))
- Bump tj-actions/changed-files from 42.0.0 to 42.0.2 ([#37](https://github.com/carlkidcrypto/purpleair_api/issues/37))
- Bump coverage from 7.4.0 to 7.4.1 ([#39](https://github.com/carlkidcrypto/purpleair_api/issues/39))
- Bump psf/black from 23.12.1 to 24.1.1 ([#40](https://github.com/carlkidcrypto/purpleair_api/issues/40))
- Bump tj-actions/changed-files from 41.0.1 to 42.0.0 ([#35](https://github.com/carlkidcrypto/purpleair_api/issues/35))

---
<a name="v1.1.3"></a>
## [v1.1.3](https://github.com/carlkidcrypto/purpleair_api/compare/v1.1.2...v1.1.3) (2024-01-04)

### Changes

#### Dependency Updates

- Bump coverage from 7.3.4 to 7.4.0 ([#31](https://github.com/carlkidcrypto/purpleair_api/issues/31))
- Bump psf/black from 23.12.0 to 23.12.1 ([#30](https://github.com/carlkidcrypto/purpleair_api/issues/30))
- Bump coverage from 7.3.3 to 7.3.4 ([#29](https://github.com/carlkidcrypto/purpleair_api/issues/29))
- Bump coverage from 7.3.2 to 7.3.3 ([#27](https://github.com/carlkidcrypto/purpleair_api/issues/27))
- Bump psf/black from 23.11.0 to 23.12.0 ([#26](https://github.com/carlkidcrypto/purpleair_api/issues/26))
- Bump actions/setup-python from 4 to 5 ([#25](https://github.com/carlkidcrypto/purpleair_api/issues/25))

#### Releases

- Release/v1.1.3 ([#32](https://github.com/carlkidcrypto/purpleair_api/issues/32))

#### Updates

- Update README.md
- Update tests.yml ([#28](https://github.com/carlkidcrypto/purpleair_api/issues/28))

#### Workflows

- Workflows

#### YML

- YML & Reqs

---
<a name="v1.1.2"></a>
## [v1.1.2](https://github.com/carlkidcrypto/purpleair_api/compare/v1.1.1...v1.1.2) (2023-11-11)

### Changes

#### Dependency Updates

- Bump psf/black from 23.10.1 to 23.11.0 ([#23](https://github.com/carlkidcrypto/purpleair_api/issues/23))
- Bump psf/black from 23.10.0 to 23.10.1 ([#22](https://github.com/carlkidcrypto/purpleair_api/issues/22))
- Bump psf/black from 23.9.1 to 23.10.0 ([#21](https://github.com/carlkidcrypto/purpleair_api/issues/21))

#### Feature

- Feature/minor improvements to use helpers ([#24](https://github.com/carlkidcrypto/purpleair_api/issues/24))

---
<a name="v1.1.1"></a>
## [v1.1.1](https://github.com/carlkidcrypto/purpleair_api/compare/v1.1.1.a0...v1.1.1) (2023-09-22)

### Changes

#### Feature

- Feature/wrap up 1.1.1 release ([#20](https://github.com/carlkidcrypto/purpleair_api/issues/20))

#### Updates

- Update README.md

---
<a name="v1.1.1.a0"></a>
## [v1.1.1.a0](https://github.com/carlkidcrypto/purpleair_api/compare/v1.1.0...v1.1.1.a0) (2023-09-19)

### Changes

#### Feature

- Feature/multiple local network sensors  ([#19](https://github.com/carlkidcrypto/purpleair_api/issues/19))

---
<a name="v1.1.0"></a>
## [v1.1.0](https://github.com/carlkidcrypto/purpleair_api/compare/v1.1.0a1...v1.1.0) (2023-09-13)

### Changes

#### 12

- 12 update readme for v110 ([#18](https://github.com/carlkidcrypto/purpleair_api/issues/18))

#### Dependency Updates

- Bump actions/checkout from 3 to 4 ([#14](https://github.com/carlkidcrypto/purpleair_api/issues/14))
- Bump psf/black from 23.7.0 to 23.9.1 ([#15](https://github.com/carlkidcrypto/purpleair_api/issues/15))
- Bump psf/black from 23.3.0 to 23.7.0 ([#13](https://github.com/carlkidcrypto/purpleair_api/issues/13))

#### Feature

- Feature/work more on tests workflow ([#17](https://github.com/carlkidcrypto/purpleair_api/issues/17))
- Feature/10 unit tests ([#16](https://github.com/carlkidcrypto/purpleair_api/issues/16))

---
<a name="v1.1.0a1"></a>
## [v1.1.0a1](https://github.com/carlkidcrypto/purpleair_api/compare/v1.0.2...v1.1.0a1) (2023-06-25)

### Changes

#### Feature

- Feature/9 local paa requests ([#11](https://github.com/carlkidcrypto/purpleair_api/issues/11))

---
<a name="v1.0.2"></a>
## [v1.0.2](https://github.com/carlkidcrypto/purpleair_api/compare/v1.0.2a1...v1.0.2) (2023-06-13)

### Changes

#### V1

- V1.0.2 ([#8](https://github.com/carlkidcrypto/purpleair_api/issues/8))

---
<a name="v1.0.2a1"></a>
## [v1.0.2a1](https://github.com/carlkidcrypto/purpleair_api/compare/v1.0.1...v1.0.2a1) (2023-05-17)

### Changes

#### Bugfix

- Bugfix/reducing down mem foot print ([#7](https://github.com/carlkidcrypto/purpleair_api/issues/7))

#### Carlkid1499

- carlkid1499 --> to carlkidcrypto

#### Dependency Updates

- Bump psf/black from 23.1.0 to 23.3.0 ([#6](https://github.com/carlkidcrypto/purpleair_api/issues/6))

#### Updates

- Update README.md

---
<a name="v1.0.1"></a>
## [v1.0.1](https://github.com/carlkidcrypto/purpleair_api/compare/v1.0.1a2...v1.0.1) (2023-02-23)

### Changes

#### Prep

- Prep Work For V1.0.1

#### Updates

- Update PurpleAirAPI.py

---
<a name="v1.0.1a2"></a>
## [v1.0.1a2](https://github.com/carlkidcrypto/purpleair_api/compare/v1.0.1a1...v1.0.1a2) (2023-02-21)

### Changes

#### Encode

- Encode UTF-8

---
<a name="v1.0.1a1"></a>
## [v1.0.1a1](https://github.com/carlkidcrypto/purpleair_api/compare/v1.0.1a0...v1.0.1a1) (2023-02-21)

### Changes

#### Updates

- Update PurpleAirAPI.py

#### V1

- v1.0.1a1

---
<a name="v1.0.1a0"></a>
## [v1.0.1a0](https://github.com/carlkidcrypto/purpleair_api/compare/v1.0.0...v1.0.1a0) (2023-02-19)

### Changes

#### Bugfix

- Bugfix/fixing bugs for new data loggers feature ([#5](https://github.com/carlkidcrypto/purpleair_api/issues/5))

---
<a name="v1.0.0"></a>
## [v1.0.0](https://github.com/carlkidcrypto/purpleair_api/compare/v1.0.0a2...v1.0.0) (2023-02-18)

### Changes

#### Feature

- Feature/prep for v1.0.0 release ([#4](https://github.com/carlkidcrypto/purpleair_api/issues/4))

---
<a name="v1.0.0a2"></a>
## v1.0.0a2 (2023-02-15)

### Changes

#### Black

- Black

#### Cleanup

- Cleanup and Docs

#### Feature

- Feature/docs docs docs ([#3](https://github.com/carlkidcrypto/purpleair_api/issues/3))
- Feature/move latest code over ([#2](https://github.com/carlkidcrypto/purpleair_api/issues/2))

#### Initial Commits

- Initial Move
- Initial commit

#### More

- More Prep Work

#### Prep

- Prep Work

#### Rename

- Rename

### Merged Pull Requests

- Merge pull request [#1](https://github.com/carlkidcrypto/purpleair_api/issues/1) from carlkid1499/feature/move_purpleair_api_from_purpleair_data_logger

---
