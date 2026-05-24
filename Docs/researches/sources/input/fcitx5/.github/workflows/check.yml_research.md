# Research: sources/input/fcitx5/.github/workflows/check.yml

Source group: `group-022538-d6dfcca5a98a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/.github/workflows/check.yml`

### Purpose
Defines the main CI pipeline for `fcitx5`: formatting gate, Linux build/test (gcc + clang), Windows build/test, and CodeQL analysis. It runs on pushes/PRs to `master` and manual dispatch.

### Important Symbols / Configuration
- Workflow triggers:
  - `push` / `pull_request` on `master`
  - `workflow_dispatch`
- Jobs:
  - `clang-format` (Arch Linux container) checks style via `fcitx/github-actions@clang-format`.
  - `check` depends on `clang-format`, uses matrix:
    - `compiler: gcc` with `CXX=g++`
    - `compiler: clang` with `CXX=clang++`
  - `check-windows` depends on `clang-format`, runs on `windows-2025`.
- Reusable action:
  - `fcitx/github-actions@cmake` used to build/install both `xcb-imdkit` and `fcitx5`.
- Code scanning:
  - `github/codeql-action/init@v3` (`languages: cpp`, `source-root: fcitx5`)
  - `github/codeql-action/analyze@v2`
- Caching:
  - `actions/cache@v4` for `fcitx5/**/*.tar.*`
  - key based on `hashFiles('fcitx5/src/modules/spell/CMakeLists.txt')`.

### Dependencies
- Linux container packages via `pacman`: build stack (`base-devel`, `cmake`, `ninja`, `clang`), GUI/text/input deps (`xcb-util*`, `wayland*`, `pango`, `cairo`, `libxkb*`, `enchant`, etc.), plus `git`.
- Windows (MSYS2 clang64) packages: `extra-cmake-modules`, `dlfcn`, `libuv`, `clang`, `cmake`, `ninja`, `pkgconf`, `gettext-tools`.
- External repo dependency in CI: `fcitx/xcb-imdkit` checked out and installed before building `fcitx5`.

### Integration Role
- Enforces style as an early gate (`needs: clang-format`).
- Validates Linux portability across two compilers and runs test suite (`ctest`).
- Validates a reduced-feature Windows build using explicit `-DENABLE_*` toggles to avoid unavailable platform components.
- Adds security/static-analysis signal via CodeQL.

### Risks / Fragility
- Trigger only on `master`; branch strategy changes could bypass CI if not updated.
- Uses floating environments (`ubuntu-latest`, `archlinux:latest`, `windows-2025`) and unpinned custom action tag (`fcitx/github-actions@cmake`), which can introduce nondeterminism.
- Linux job performs full `pacman -Syu` in container, potentially changing toolchain behavior over time.
- Cache key tied to one CMake file may miss invalidation cases from other data-source changes.
- Windows build disables many features; it validates buildability, not full runtime parity.

### Study Notes
- CI architecture is “style gate -> multi-platform build/test -> security scan”.
- `xcb-imdkit` is treated as a prerequisite built from source in CI, implying tight integration with `fcitx5`.
- Windows path demonstrates intended minimal supported feature set and flags likely useful for local Windows troubleshooting.

