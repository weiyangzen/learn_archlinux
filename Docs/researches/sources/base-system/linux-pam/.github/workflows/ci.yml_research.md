# Research: sources/base-system/linux-pam/.github/workflows/ci.yml

Source group: `group-003685-4d313fae938c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/.github/workflows/ci.yml`

### Purpose
Defines repository CI for `push` and `pull_request` events, with two goals:
1. Fast hygiene check for whitespace errors.
2. Broad build validation across compiler and feature variants.

### Important Symbols / Configuration
- `name: CI`
- `on: [push, pull_request]`: runs on both direct pushes and PRs.
- `permissions: {}`: least-privilege default token scope.
- `concurrency.group: ${{ github.workflow }}-${{ github.event.pull_request.number || github.ref }}` with `cancel-in-progress: true`:
  prevents stale duplicate runs per PR/ref.
- Global `env: VERBOSE: 1`: likely enables verbose build scripts.

Job: `whitespace-errors`
- Uses pinned `actions/checkout` SHA (`v6.0.2` comment).
- Runs:  
  `git diff-index --check --cached 4b825dc...`
  (empty tree object) to detect whitespace issues in staged/indexed content.

Job: `build-check`
- Runner: `ubuntu-24.04`.
- Matrix:
  - Compilers: `gcc-14..gcc-9`, `clang-19..clang-14`.
  - Variants: `base`, `debug`, `logind`, `openssl`, `sanitizers`, `novendordir`.
  - Excludes sanitizers on all clang entries listed.
- Per-variant environment setup via `case`:
  - `debug` → `ENABLE_DEBUG=yes`
  - `logind` → `USE_LOGIND=yes`
  - `openssl` → `USE_OPENSSL=yes`
  - `sanitizers` → ASan/UBSan `CFLAGS`, `LDFLAGS`, runtime options
  - `novendordir` → `VENDORDIR=` (empty)
- Build flow:
  1. `ci/install-dependencies.sh`
  2. `ci/build.sh`

### Dependencies
- External action: `actions/checkout` at pinned commit.
- Internal scripts: `ci/install-dependencies.sh`, `ci/build.sh`.
- Toolchain availability on runner: specified GCC/Clang versions.
- Sanitizer runtime support for GCC sanitizers on Ubuntu image.

### Integration Role
This workflow is the primary automated quality gate for linux-pam buildability across multiple toolchains and feature toggles, catching:
- style-level regressions (whitespace),
- compile/link regressions,
- sanitizer-detectable undefined behavior/memory issues (GCC sanitizer lane).

### Risks / Fragility
- Large matrix (high CI cost/time) may slow feedback.
- Toolchain version availability on `ubuntu-24.04` is an external dependency risk.
- Sanitizer coverage excludes clang, reducing cross-compiler sanitizer signal.
- `git diff-index --cached` behavior depends on checkout/index state; if CI semantics change, whitespace job sensitivity could drift.
- Internal `ci/*.sh` scripts are single points of failure for all build lanes.

### Study Notes
- Check `ci/install-dependencies.sh` to map exact package/toolchain provisioning logic.
- Check `ci/build.sh` for how env toggles (`USE_OPENSSL`, `USE_LOGIND`, etc.) alter configure/build flags.
- Validate whether `VENDORDIR=` lane corresponds to distro packaging expectations.
- Confirm if separate test execution exists elsewhere; this file appears focused on build checks, not runtime tests.

