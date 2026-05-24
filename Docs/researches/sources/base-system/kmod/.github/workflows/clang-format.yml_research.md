# Research: sources/base-system/kmod/.github/workflows/clang-format.yml

Source group: `group-003477-2225bc8b7a5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/kmod/.github/workflows/clang-format.yml`
- **Purpose:** PR-only style gate for `master` to enforce `clang-format` consistency on changed code.
- **Important symbols/config:** `on.pull_request.branches=[master]`; `permissions.contents=read`; pinned `actions/checkout` and `yshui/git-clang-format-lint`; explicit `git fetch --depth=1 origin ${{ github.event.pull_request.base.sha }}`; `base` set to PR base SHA.
- **Dependencies:** GitHub Actions runner (`ubuntu-24.04`), git history availability for base commit, third-party action `yshui/git-clang-format-lint`.
- **Integration role:** Fast pre-merge formatting check in CI, scoped to PR deltas instead of full-tree formatting.
- **Risks:** Third-party action supply-chain risk (mitigated by SHA pinning); shallow fetch/base SHA assumptions can fail if base ref is unavailable.
- **Study notes:** This workflow is intentionally narrow (no push/schedule), so formatting regressions on direct pushes would rely on branch protections/process.

## `sources/base-system/kmod/.github/workflows/codeql.yml`
- **Purpose:** Static security/quality analysis for C/C++ (`cpp`) using CodeQL on pushes, PRs, and weekly schedule.
- **Important symbols/config:** Triggers on `master`, `ci-test`, PR to `master`, cron `30 2 * * 0`; `env.KDIR='any'`; matrix currently single container `ubuntu:24.04` with `meson_setup='-D b_sanitize=none -D build-tests=false'`; CodeQL `queries: +security-and-quality`; analysis `upload: false` then manual SARIF upload; SARIF post-filter removes `builddir/meson-private/**/testfile.c`.
- **Dependencies:** Local composite action `./.github/actions/setup-os`; Meson toolchain (`build-dev.ini`, `meson setup/compile`); GitHub CodeQL actions; `advanced-security/filter-sarif`.
- **Integration role:** Security scanning pipeline producing curated SARIF into GitHub code scanning with reduced noise from generated Meson internals.
- **Risks:** `upload: false` + manual filter/upload adds complexity (possible misconfiguration); build-tests disabled may reduce code coverage of analysis paths; relies on container/tool install correctness.
- **Study notes:** Pattern shows deliberate SARIF hygiene and deterministic action pinning; worth cross-checking `setup-os` for reproducibility guarantees.

## `sources/base-system/kmod/.github/workflows/codespell.yml`
- **Purpose:** Spell-check gate for source/docs hygiene on push/PR.
- **Important symbols/config:** Triggers on `master`, `ci-test`, PR to `master`; `codespell-project/actions-codespell` pinned; uses `.codespellignore`.
- **Dependencies:** `codespell` action behavior and repository-maintained ignore file.
- **Integration role:** Low-cost lint layer catching typos before merge.
- **Risks:** Ignore file can hide real issues if over-broad; no schedule means dormant branches may accumulate typos until push/PR.
- **Study notes:** Minimal workflow by design; high signal depends mostly on curation quality of `.codespellignore`.

## `sources/base-system/kmod/.github/workflows/coverage.yml`
- **Purpose:** Build, test, and publish code coverage reports.
- **Important symbols/config:** Same trigger pattern as main CI plus weekly cron; `env.KDIR='any'`; Meson configured with `-D b_coverage=true`; runs tests then `ninja coverage-xml`; uploads `builddir/meson-logs/coverage.xml` via Codecov action.
- **Dependencies:** Local `setup-os`; Meson/Ninja coverage target; Codecov token secret `CODECOV_TOKEN`.
- **Integration role:** Complements functional CI with test coverage telemetry for regression monitoring.
- **Risks:** Secret/token availability required; single matrix entry limits environment diversity of coverage; coverage can be skewed by container/tool differences.
- **Study notes:** Uses containerized reproducible environment and pinned actions; coverage generation is Meson-native, reducing custom scripting.

## `sources/base-system/kmod/.github/workflows/docs.yml`
- **Purpose:** Build docs and push rendered HTML into separate docs repo (`kmod-project.github.io`), then trigger publish flow.
- **Important symbols/config:** Trigger on pushes to `master`, `ci-test-docs`, and tags `v*`; concurrency group `pages` with `cancel-in-progress=false`; Meson docs build `-Ddocs=true`; extracts `DOC_VERSION` from branch or tag ref; pushes `builddir/libkmod/docs/html` into target repo branch `pages` under `${DOC_VERSION}`; repository dispatch event `publish-doc`.
- **Dependencies:** Local `setup-os`; secrets `KMOD_DOCS`; third-party push action (`QXIP/...`) and `peter-evans/repository-dispatch`.
- **Integration role:** Decouples documentation hosting/deployment from core source repo while keeping automated versioned docs publishing.
- **Risks:** Cross-repo write token has elevated impact if leaked/misused; `ubuntu-latest` runner drift (vs pinned `ubuntu-24.04` elsewhere); docs path coupling to Meson output layout.
- **Study notes:** Two-step publish (content push + dispatch) suggests downstream site has its own build/publish automation.

## `sources/base-system/kmod/.github/workflows/main.yml`
- **Purpose:** Primary multi-environment build/test/install/dist CI for kmod using Meson across distro containers and configuration variants.
- **Important symbols/config:** Triggers on push/PR/schedule; matrix spans `alpine`, `archlinux`, `debian` (bookworm/unstable), `fedora`, `ubuntu` (22.04/24.04), plus special variants for compression/dlopen/linker/moduledir; uses sparse checkout of local action first, then full checkout; helper functions `should_fail/should_pass` validate Meson option constraints; staged steps: `configure checks`, `configure`, `build`, `test`, `install`, `distcheck`; loops delegated through `.github/functions.sh` `for_each_config`.
- **Dependencies:** Local composite action `.github/actions/setup-os`; `.github/functions.sh`; `build-dev.ini`; Meson and toolchain support for multi-compiler/bitness/linker modes.
- **Integration role:** Core quality gate validating portability and option semantics, not just successful default build.
- **Risks:** Matrix complexity raises maintenance burden and CI time; in-script TODOs indicate known reduced coverage for 32-bit/sanitizers; sparse checkout ownership workaround (`safe.directory '*'`) broadens git trust; container `latest` tags can introduce nondeterminism.
- **Study notes:** Strong emphasis on negative testing of configure-time invariants and packaging (`meson dist`), which is often missing in simpler CI setups.

