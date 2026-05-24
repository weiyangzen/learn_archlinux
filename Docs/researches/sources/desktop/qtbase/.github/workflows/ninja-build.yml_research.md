# Research: sources/desktop/qtbase/.github/workflows/ninja-build.yml

Source group: `group-013336-73970cfa9f48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/.github/workflows/ninja-build.yml`

**Purpose**
- Defines a GitHub Actions “Smoke build” workflow for QtBase on every `push`.
- Optimized for fast signal, not full validation: debug/no PCH/no tests/examples, system libs where possible, and `ccache`.

**Important Symbols / Configuration**
- Workflow name: `Smoke build`; trigger: `on: push`.
- Global env:
  - `BRANCH=dev`
  - `BRANCH_REF=refs/heads/dev` (used in cache restore fallback).
- Single job `build` with matrix entries:
  - `ubuntu-20.04`, `ubuntu-18.04`, `macos-10.15`, `windows-2019`.
  - Per-OS fields: `deps`, `tools`, `install_cmd`, optional `install_cmd_postfix`, `configure_flags`.
- Key configure baseline:
  - `-opensource -confirm-license -ccache -no-pch -debug -nomake tests -nomake examples`
  - plus per-OS `configure_flags` choosing `-system-*` vs `-qt-*` libraries.
- Cache strategy:
  - `actions/cache@v2` on `${{ runner.temp }}/ccache`.
  - Unique key includes `github.run_id` (forces save each successful run).
  - Broad `restore-keys` to recover recent cache by OS/branch.

**Dependencies**
- Build/install tooling: `ninja`, `ccache`, `pkg-config` (macOS), `gcc-10` (Ubuntu 18.04), Chocolatey on Windows.
- Library dependencies vary by OS; Linux/macOS prefer system packages (`sqlite`, `pcre2`, `zlib`, `freetype`, `png`, `jpeg`, `harfbuzz`, `libb2`, `double-conversion`, plus `libmd4c` on Ubuntu 20.04).
- On Windows, several libs intentionally bundled (`-qt-*`) due to package/header/toolchain constraints.

**Integration Role**
- CI smoke gate for cross-platform build health in `qtbase`.
- Complements heavier pipelines by quickly detecting compile/configure regressions across major OS/toolchain combinations.
- Failure diagnostics print CMake logs/cache for triage.

**Risks / Fragility**
- Uses older action versions (`actions/checkout@v2`, `actions/cache@v2`), and older runners (`ubuntu-18.04`, `macos-10.15`, `windows-2019`) that may age out or drift.
- Package availability/version drift can break “system lib” detection (already noted inline for `libb2`, `harfbuzz`, `md4c`).
- Windows-specific environment cleanup (`rm -rf PostgreSQL`) implies fragile hosted-runner assumptions.
- Cache key design guarantees miss on primary key each run; relies entirely on restore-keys quality for hit rate.
- `printenv` may expose broad environment details in logs.

**Study Notes**
- Inline comments are high-value: they document why certain `-qt-*` fallbacks and prep steps exist.
- Good file to compare with other Qt CI workflows for policy differences (speed vs coverage, system vs bundled deps, toolchain pinning).
- If modernizing, likely focus areas: runner image updates, action version bumps, and reevaluating per-OS dependency choices.

