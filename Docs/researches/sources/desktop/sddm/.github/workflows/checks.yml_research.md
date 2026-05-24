# Research: sources/desktop/sddm/.github/workflows/checks.yml

Source group: `group-017510-d4ca1ca446aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/sddm/.github/workflows/build.yml`

**Purpose**
- Main CI build-and-test matrix for SDDM across multiple Linux distributions, compilers, and Qt versions.
- Verifies that source builds, installs, and passes tests in containerized environments.

**Important symbols / configuration**
- Trigger: `push`/`pull_request` on `master` and `develop`.
- Global env: `CLAZY_CHECKS: "level1"` (controls clazy analysis strictness when `clazy` is used as C++ compiler wrapper).
- Job gate: skips when commit message contains `ci skip`.
- Matrix axes:
  - `container-image`: Fedora rawhide, openSUSE tumbleweed, Ubuntu 22.04/24.04, plus CentOS Stream 9 via `include`.
  - `compiler`: `gcc`, `clang`.
  - `qt`: default `qt5`, plus `qt6` Ubuntu 24.04 include cases.
- Build config:
  - Sets `BUILD_WITH_QT6` ON/OFF from matrix.
  - For clang jobs: `CC=clang`, `CXX=clazy` (not `clang++`), enabling static checks during compilation.
  - Detects `LOGIN_DEFS_PATH` as `/usr/etc/login.defs` fallback `/etc/login.defs`.
  - CMake flags include `BUILD_MAN_PAGES=ON`.

**Dependencies**
- GitHub Actions: `actions/checkout@v3`.
- RPM-like containers: `dnf`/`dnf5`, `builddep sddm`, optional Fedora Qt5 dev packages, `clang`, `clazy`, CentOS-specific `crb` + `epel-release`.
- Debian-like containers: enables `deb-src`, runs `apt-get build-dep sddm`, installs clang/clazy and Qt5/Qt6-specific dev/runtime QML modules.

**Integration role**
- Core validation pipeline for portability and toolchain compatibility.
- Ensures both Qt5 and Qt6 build paths remain healthy (at least on Ubuntu for Qt6).
- Acts as regression signal before merge for compile/test/install behavior.

**Risks**
- `github.event.head_commit.message` may be absent/non-representative on some PR events; skip logic could be brittle.
- Fedora rawhide/openSUSE rolling images can cause non-deterministic failures from upstream package churn.
- Using `CXX=clazy` may introduce analyzer-specific breakages not seen with pure `clang++`.
- Enabling source repos via `sed` on Ubuntu sources files is format-sensitive; distro image changes can break setup.
- `make install` in CI can hide packaging assumptions (writes into container FS) but not packaging metadata issues.

**Study notes**
- Matrix intentionally balances breadth (distros/compilers) with targeted Qt6 coverage rather than full cross-product.
- `builddep sddm` indicates CI relies on distro packaging metadata as dependency source of truth.
- `LOGIN_DEFS_PATH` handling suggests runtime/user-management behavior depends on distro-specific file layout.

---

### `sources/desktop/sddm/.github/workflows/checks.yml`

**Purpose**
- Lightweight, fast “checks” workflow focused on QML/JavaScript lint validation.

**Important symbols / configuration**
- Trigger:
  - `push` on `master`, `develop`, and tags `v*`.
  - PR events: `opened`, `synchronize`, `reopened`, `edited`.
- Job gate: same `ci skip` commit-message filter.
- Single job `qml` on `ubuntu-latest`.
- Uses pinned action commit: `liri-infra/qmllint-action@8bfbc8...` for reproducibility.

**Dependencies**
- `actions/checkout@v3` with `fetch-depth: 1` (minimal history).
- `liri-infra/qmllint-action` and `GITHUB_TOKEN` secret for action operation/API access.

**Integration role**
- Separates lint/static checks from heavyweight build matrix, providing faster feedback on UI script quality.
- Complements `build.yml` by validating QML/JS correctness beyond C++ compile/test paths.

**Risks**
- Commit-message skip condition has same potential event-context fragility as build workflow.
- Reliance on third-party action, even pinned, introduces external maintenance/supply-chain dependency.
- Only QML/JS linting here; no explicit formatting/style/type checks beyond qmllint scope.

**Study notes**
- Trigger on release-like tags (`v*`) implies lint quality is part of release readiness.
- PR `edited` trigger ensures metadata/body updates can re-run checks, useful when CI config or paths depend on PR state.

