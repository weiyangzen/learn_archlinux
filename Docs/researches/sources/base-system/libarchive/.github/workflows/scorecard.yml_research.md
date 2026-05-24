# Research: sources/base-system/libarchive/.github/workflows/scorecard.yml

Source group: `group-003595-a24ddfd1d5d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/libarchive/.github/workflows/ci.yml`

**Purpose**
- Main cross-platform CI pipeline for build, test, install, and packaging validation on macOS, Ubuntu, and Windows.
- Exercises both build systems (`autotools`, `cmake`) and multiple crypto backends on Ubuntu.

**Important symbols/configuration**
- Triggers: `push`, `pull_request`.
- Global permission: `contents: read`.
- Matrices:
  - macOS: `bs=[autotools, cmake]`
  - Ubuntu: `bs=[autotools, cmake]`, `crypto=[mbedtls, nettle, openssl]`
  - Windows: `be=[mingw-gcc, msvc]`, `fail-fast: false`
- Build driver scripts:
  - Unix-like: `./build/ci/build.sh -a <action>`
  - Windows: `./build/ci/github_actions/ci.cmd <action>`
- Test-related env flags:
  - `SKIP_OPEN_FD_ERR_TEST=1` (macOS/Ubuntu/distcheck)
  - `IGNORE_TRAVERSALS_TEST4=1` (macOS)
  - `CTEST_OUTPUT_ON_FAILURE=ON`
- macOS-specific override:
  - `CMAKE_ARGS` pins `liblzma` from Homebrew to avoid SDK/Xcode issue noted in comment.
- Artifacts:
  - `libarchive.tar.xz`, `libarchive-dist.tar`, `libarchive.zip` with per-matrix naming.

**Dependencies**
- External actions: `actions/checkout`, `actions/upload-artifact` (pinned by commit SHA).
- OS packages: toolchains and compression/crypto libs (`openssl`, `nettle`, `mbedtls`, `lz4`, `zstd`, `xz`, etc.).
- Internal scripts under `build/ci/` and `build/ci/github_actions/`.

**Integration role**
- Central quality gate for portability and packaging.
- Feeds downloadable artifacts for each platform/build variant.
- Distcheck job validates release-like tarball flow.

**Risks**
- `ubuntu-24.04` vs `ubuntu-latest` inconsistency across workflows may diverge behavior.
- Test skips can hide regressions in known-problem areas.
- Heavy matrix increases CI time/cost and failure surface.
- Windows `choco install mingw` and apt/choco mirrors can introduce transient failures.

**Study notes**
- `build.sh`/`ci.cmd` are the key orchestration layer; understanding them explains what each `-a` stage really does.
- Crypto matrix on Ubuntu is likely intended to catch backend-specific behavior differences.

---

## FILE: `sources/base-system/libarchive/.github/workflows/cifuzz.yml`

**Purpose**
- Pull-request fuzzing gate using OSS-Fuzz CIFuzz integration.

**Important symbols/configuration**
- Trigger: `pull_request` only.
- Job steps:
  - `build_fuzzers` (id: `build`)
  - `run_fuzzers` with `fuzz-seconds: 600`
  - Upload crash artifacts on failure when build succeeded:
    - condition: `failure() && steps.build.outcome == 'success'`
    - path: `./out/artifacts`
- Permissions: `contents: read`.

**Dependencies**
- `google/oss-fuzz/infra/cifuzz/actions/*@master` (build/run actions).
- `actions/upload-artifact` pinned SHA.
- Requires OSS-Fuzz project name `libarchive`.

**Integration role**
- Complements deterministic tests with mutation-based bug discovery on PRs.
- Provides crash artifacts for triage when fuzzing fails.

**Risks**
- Uses `@master` for OSS-Fuzz actions (unpinned, mutable supply-chain/input behavior).
- `ubuntu-latest` runner drift can change fuzzing environment.
- 600s fuzz window may miss deeper/slow-trigger bugs.

**Study notes**
- Crash artifacts path and condition are useful for debugging only reproducible build-success fuzz failures.
- Check OSS-Fuzz project config for which targets are actually built and exercised.

---

## FILE: `sources/base-system/libarchive/.github/workflows/codeql.yml`

**Purpose**
- Static security and quality analysis via GitHub CodeQL for C/C++.

**Important symbols/configuration**
- Triggers:
  - `push` on `master`, `3.5`
  - `pull_request` on `master`
  - Weekly schedule: `49 4 * * 2`
- Job permissions:
  - workflow default `contents: read`
  - job-level `actions: read`, `security-events: write`
- Matrix: `language: [cpp]`
- Steps: `checkout` → `codeql init` (`queries: +security-and-quality`) → `autobuild` → `analyze`.
- CodeQL action pinned by commit SHA (`v4.31.9`).

**Dependencies**
- `actions/checkout`, `github/codeql-action/*`.
- Successful CodeQL autobuild inference for this repo’s build system.

**Integration role**
- Security scanning pipeline feeding GitHub code scanning alerts.
- Scheduled run catches issues outside active PR traffic.

**Risks**
- `autobuild` can miss nonstandard build paths; coverage depends on detection quality.
- PR analysis limited to `master` target branch; other branch PRs may not get scanning.

**Study notes**
- If scan coverage seems low, replacing `autobuild` with explicit configure/build commands is the usual hardening path.

---

## FILE: `sources/base-system/libarchive/.github/workflows/scorecard.yml`

**Purpose**
- Supply-chain posture assessment using OpenSSF Scorecard, with SARIF upload and optional public publishing.

**Important symbols/configuration**
- Triggers:
  - `branch_protection_rule`
  - Weekly schedule: `42 8 * * 0`
  - `push` on `master`
- Default permissions: `read-all`.
- Job-level extra permissions:
  - `security-events: write` (upload SARIF to code scanning)
  - `id-token: write` (publish/badge flow)
- Steps:
  - Checkout with `persist-credentials: false`
  - `ossf/scorecard-action` with `results_file: results.sarif`, `results_format: sarif`, `publish_results: true`
  - Upload SARIF artifact (retention 5 days)
  - Upload SARIF to GitHub code scanning
- Actions are commit-pinned.

**Dependencies**
- `ossf/scorecard-action`, `github/codeql-action/upload-sarif`, `actions/upload-artifact`, `actions/checkout`.
- OIDC/token permissions for publishing results.

**Integration role**
- Provides policy/security-hygiene signals (not code correctness) into security dashboards.
- Adds periodic and event-driven supply-chain monitoring.

**Risks**
- `publish_results: true` exposes score data externally by design (intended, but policy-sensitive).
- Scorecard checks can fluctuate due to repo settings/policy changes unrelated to code.

**Study notes**
- `branch_protection_rule` trigger specifically supports Scorecard’s branch-protection check freshness.
- `persist-credentials: false` reduces credential persistence risk during checkout.

