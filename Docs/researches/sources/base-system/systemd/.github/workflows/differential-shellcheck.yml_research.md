# Research: sources/base-system/systemd/.github/workflows/differential-shellcheck.yml

Source group: `group-008409-d9174873c25a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/.github/workflows/build-test.sh`
- **Purpose:** CI driver script that stress-tests `meson setup` + compile across multiple build-option combinations.
- **Important symbols/configuration:** `ARGS` matrix of Meson option sets; `PACKAGES` apt deps; env-required `COMPILER`, `COMPILER_VERSION`, `LINKER`; conditional `FEATURES` tweaks (e.g., `-Dbpf-framework=disabled` on Jammy).
- **Dependencies:** Ubuntu apt repos, optional LLVM apt repo / GCC PPA, `meson`/`ninja` from pinned pip requirements, `sbverify`, `git clean`.
- **Integration role:** Executed by `build-test.yml`; validates compiler/linker/toolchain combinations and feature toggles before merge.
- **Risks:** Heavy reliance on external apt repos and distro state; `git clean -dxf` assumes disposable workspace; architecture-conditional deps can hide platform-specific failures.
- **Study notes:** Good reference for supported build flags and minimal/feature-disabled configurations expected to work.

## `sources/base-system/systemd/.github/workflows/build-test.yml`
- **Purpose:** GitHub Actions workflow orchestrating build-matrix checks using `build-test.sh`.
- **Important symbols/configuration:** matrix over compiler/version/linker; extra architecture runners; oldest Python run on Ubuntu 22.04 (`python-version: 3.9`, `CUSTOM_PYTHON=1`).
- **Dependencies:** `actions/checkout`, `actions/setup-python`, hosted runners (`ubuntu-24.04`, arm/ppc64le/s390x).
- **Integration role:** PR gate on source/build-system related paths (`meson.build`, `src/**`, fuzz dirs, workflow files).
- **Risks:** Matrix breadth increases CI time/cost; correctness depends on runner availability and apt ecosystem.
- **Study notes:** Concurrency key includes env+runner+python to avoid stale overlapping runs.

## `sources/base-system/systemd/.github/workflows/cflite-pr.yml`
- **Purpose:** ClusterFuzzLite PR fuzzing workflow.
- **Important symbols/configuration:** sanitizers matrix (`address`, `undefined`, `memory`); `mode: code-change`; `fuzz-seconds: 1200`.
- **Dependencies:** `google/clusterfuzzlite` build/run actions, `GITHUB_TOKEN`.
- **Integration role:** Fuzzes only PR deltas; restricted by `if` condition to non-upstream forks or Dependabot in upstream repo.
- **Risks:** Conditional logic may unintentionally skip desired upstream PR coverage; 1200s fuzzing still shallow for deep bugs.
- **Study notes:** Complements full CIFuzz workflow; tailored for lightweight PR-time signal.

## `sources/base-system/systemd/.github/workflows/cifuzz.yml`
- **Purpose:** OSS-Fuzz CIFuzz integration for PRs and main pushes.
- **Important symbols/configuration:** sanitizers matrix + `i386` include for address sanitizer; SARIF generation/upload; artifact upload on failures.
- **Dependencies:** `google/oss-fuzz` CIFuzz actions, `github/codeql-action/upload-sarif`, GitHub Security tab permissions.
- **Integration role:** Security-focused CI path for upstream repo (`if: github.repository == 'systemd/systemd'`), reporting findings via SARIF and crash artifacts.
- **Risks:** Uses `@master` for OSS-Fuzz actions (supply-chain/reproducibility risk); line-context mismatches can reduce actionable inline mapping.
- **Study notes:** Trigger path filters mirror build/test-sensitive files to control CI load.

## `sources/base-system/systemd/.github/workflows/claude-review.yml`
- **Purpose:** Multi-job AI PR review pipeline (setup/review/post) using Claude via AWS Bedrock.
- **Important symbols/configuration:** `pull_request_target` + comment/review triggers; strict trust-gating conditions; structured JSON schema for review output; artifact handoff (`pr-context.json`, `review-result.json`).
- **Dependencies:** GitHub Script API, AWS OIDC credentials, Claude CLI install script, `jq`, worktrees, GraphQL thread resolution.
- **Integration role:** Automates review comment generation, tracking-comment lifecycle, dedup/resolution across reruns.
- **Risks:** `pull_request_target` is sensitive; security relies on strict permission split and trigger guards. External installer (`curl | bash`) is operational/supply-chain risk. Workflow complexity raises maintenance burden.
- **Study notes:** Strong least-privilege design: write perms isolated to setup/post, read+OIDC in review.

## `sources/base-system/systemd/.github/workflows/coverage.yml`
- **Purpose:** Scheduled/PR integration-test coverage collection and upload.
- **Important symbols/configuration:** nightly cron, mkosi Arch tools-tree, Btrfs workspace, `COVERAGE=1`, lcov initial + merged tracefiles, Coveralls upload.
- **Dependencies:** `systemd/mkosi`, `lcov`, loop devices/mount, Coveralls action, integration test suite.
- **Integration role:** Measures runtime coverage from integration tests in image-like environment.
- **Risks:** Disk/loop/mount operations are fragile on hosted runners; asynchronous deletion and large image files can fail under quota/perf pressure.
- **Study notes:** Captures initial baseline then test coverage for better differential accounting.

## `sources/base-system/systemd/.github/workflows/coverity.yml`
- **Purpose:** Daily Coverity static analysis run.
- **Important symbols/configuration:** cron midnight, secrets-driven Coverity token/email, setup reuse via `unit-tests.sh SETUP`, then `tools/coverity.sh`.
- **Dependencies:** Coverity credentials, apt build deps, bpftool path workaround.
- **Integration role:** Adds commercial/static-analysis signal beyond clang-tidy/coccinelle/fuzzing.
- **Risks:** Secret/config drift can silently disable value; scheduled-only means slower feedback loop.
- **Study notes:** Explicitly upstream-only (`systemd/systemd`).

## `sources/base-system/systemd/.github/workflows/development-freeze.yml`
- **Purpose:** Enforce development-freeze policy after PR metadata workflow completes.
- **Important symbols/configuration:** triggered by `workflow_run` of “Gather Pull Request Metadata”; consumes artifact and invokes `devel-freezer`.
- **Dependencies:** Red Hat plumber actions (`download-artifact`, `devel-freezer`), PR metadata artifact.
- **Integration role:** Policy automation layer tied to PR metadata pipeline.
- **Risks:** Cross-workflow artifact coupling; if metadata job changes/fails, freezer can stop functioning.
- **Study notes:** 20-second validation delay allows label/milestone adjustments before enforcement.

## `sources/base-system/systemd/.github/workflows/differential-shellcheck.yml`
- **Purpose:** Differential ShellCheck linting for changed shell scripts.
- **Important symbols/configuration:** runs on main pushes + PRs; excludes `.in`, bash completion, zsh completion paths.
- **Dependencies:** `redhat-plumbers-in-action/differential-shellcheck`, security-events write permissions.
- **Integration role:** Adds targeted shell lint feedback without full-repo noise.
- **Risks:** Exclusions reduce false positives but may hide genuine issues in excluded script-like files.
- **Study notes:** Disabled for `systemd-security` repo name via job `if`.

## `sources/base-system/systemd/.github/workflows/gather-pr-metadata.yml`
- **Purpose:** Collect PR metadata and publish it as short-lived artifact.
- **Important symbols/configuration:** main-branch PR trigger; artifact retention 1 day.
- **Dependencies:** `gather-pull-request-metadata` action, `upload-artifact`.
- **Integration role:** Upstream feeder workflow for freeze automation (`development-freeze.yml`).
- **Risks:** Short retention may break delayed downstream consumers.
- **Study notes:** Keeps logic modular by separating metadata extraction from policy enforcement.

## `sources/base-system/systemd/.github/workflows/issue-labeler.yml`
- **Purpose:** Apply component labels to newly opened issues based on issue forms.
- **Important symbols/configuration:** matrix over templates (`bug_report.yml`, `feature_request.yml`); parse then label.
- **Dependencies:** `stefanbuck/github-issue-parser`, `advanced-issue-labeler`, issue templates in repo.
- **Integration role:** Improves triage routing quality from the moment issue is created.
- **Risks:** Template/schema drift can break parsing and silently miss labels.
- **Study notes:** Uses `issues: write` permission only where needed.

## `sources/base-system/systemd/.github/workflows/labeler.yml`
- **Purpose:** PR label automation for path-based and workflow-state-based labels.
- **Important symbols/configuration:** `pull_request_target` and `issue_comment` triggers; `actions/labeler` config file; custom GitHub Script logic for `please-review`, cleanup on close.
- **Dependencies:** `actions/labeler`, `actions/github-script`, `.github/labeler.yml`.
- **Integration role:** Encodes project triage workflow (auto add/remove lifecycle labels).
- **Risks:** `pull_request_target` requires careful script safety; label-name drift can break logic; non-idempotent expectations may cause noisy label churn.
- **Study notes:** Separates path-policy labeling from workflow-status label adjustments.

## `sources/base-system/systemd/.github/workflows/linter.yml`
- **Purpose:** Broad lint/static checks pipeline for PRs.
- **Important symbols/configuration:** super-linter (GitHub Actions config), tab-ban grep for specific Python files, mkosi-based mypy/ruff/clang-tidy/coccinelle runs.
- **Dependencies:** `super-linter`, `systemd/mkosi`, Python tooling, Meson test suites.
- **Integration role:** Consolidates style, typing, static-analysis, and C semantic patch checks.
- **Risks:** Mixed host/container toolchains can create reproducibility friction; linter action versions and rule configs are high-impact.
- **Study notes:** Full git history checkout is intentional for differential tooling accuracy.

## `sources/base-system/systemd/.github/workflows/make-release.yml`
- **Purpose:** Create GitHub releases on tag push.
- **Important symbols/configuration:** triggers on `v*`; `prerelease` for `-rc`; upstream repo publishes as draft.
- **Dependencies:** `softprops/action-gh-release`.
- **Integration role:** Release automation endpoint after tagging.
- **Risks:** Tag naming convention is single control point; accidental tags can trigger release flow.
- **Study notes:** Minimal workflow by design; policy mostly encoded in expression logic.

## `sources/base-system/systemd/.github/workflows/mkosi.yml`
- **Purpose:** Heavy integration CI building/boot-testing mkosi images across distro/release matrix.
- **Important symbols/configuration:** large matrix (arch/debian/ubuntu/fedora/opensuse/centos + ARM runner); Btrfs workspace; mkosi local config with env toggles (`WITH_DEBUG`, `SANITIZERS`, `LLVM`, `SYSEXT`); optional shim secure-boot prep.
- **Dependencies:** `systemd/mkosi`, loop devices, qemu/kvm behavior flags, Meson integration tests, artifact uploads.
- **Integration role:** End-to-end packaging/runtime validation across multiple distro ecosystems.
- **Risks:** Resource-intensive and runner-fragile; distro-specific hacks (`bpf-framework=disabled`, opensuse mirror override, shim setup) indicate portability edge cases.
- **Study notes:** Includes source-pollution checks (`git status/diff` + `pkg/*`) to catch bad build scripts.

## `sources/base-system/systemd/.github/workflows/requirements.txt`
- **Purpose:** Pin Python build-tool versions used by workflows.
- **Important symbols/configuration:** exact versions (`meson==1.11.1`, `ninja==1.13.0`) with strict `--hash` constraints.
- **Dependencies:** pip hash-checking mode.
- **Integration role:** Ensures consistent Meson/Ninja behavior independent of distro package versions.
- **Risks:** Upstream package hash/version changes require maintenance; stale pins may block needed features or bugfixes.
- **Study notes:** Used by `build-test.sh` and `unit-tests.sh` to normalize tooling.

## `sources/base-system/systemd/.github/workflows/scorecards.yml`
- **Purpose:** OSSF Scorecards supply-chain security analysis.
- **Important symbols/configuration:** scheduled weekly + main push + config PR changes; SARIF output; publish disabled on PR events.
- **Dependencies:** `ossf/scorecard-action`, OIDC token permission.
- **Integration role:** Repository-level security posture monitoring.
- **Risks:** Mostly advisory; signal quality depends on scorecard checks and repo policy alignment.
- **Study notes:** Default permissions are `read-all`, with narrow escalation for badge/OIDC.

## `sources/base-system/systemd/.github/workflows/unit-tests.sh`
- **Purpose:** Multi-phase local/CI driver for setup, unit test runs, sanitizer runs, cleanup.
- **Important symbols/configuration:** `PHASES` dispatch; dependency install + source repos enablement; compiler-mode branches (`RUN_*`), ASAN/UBSAN env options, watchdog workaround, `run_meson` helper logging full meson logs.
- **Dependencies:** apt build deps, pip requirements, Meson/Ninja, clang/gcc, bpftool workaround, privileged operations.
- **Integration role:** Core script called by `unit-tests.yml` and setup-reused by `coverity.yml`.
- **Risks:** Privileged filesystem/env mutations (`/etc/machine-id`, apt sources, `/home/runner` perms) can be brittle; long script with phase coupling increases regression risk.
- **Study notes:** Encodes important CI-specific stability workarounds (timezone check, watchdog output, architecture timeout multiplier).

## `sources/base-system/systemd/.github/workflows/unit-tests.yml`
- **Purpose:** Workflow orchestrating unit-test phase matrix and separate musl/postmarketOS job.
- **Important symbols/configuration:** run-phase matrix (`GCC`, `CLANG`, sanitizer modes, release mode) plus multi-arch include entries; calls `unit-tests.sh` for setup/run.
- **Dependencies:** hosted runners incl. arm/ppc64le/s390x, `systemd/mkosi` for musl job, external `apk.static` download with SHA256 verification.
- **Integration role:** Main PR gate for native unit test correctness and sanitizer coverage; adds libc-variant confidence via musl build/test.
- **Risks:** External binary fetch for `apk` is a supply/dependency risk despite checksum pinning; matrix size impacts CI latency.
- **Study notes:** Uses `sudo --preserve-env` filtering to avoid XDG env leakage issues across privilege boundary.

