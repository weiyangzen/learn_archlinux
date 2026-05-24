# Research: sources/base-system/networkmanager/src/c-list/.github/workflows/ci.yml

Source group: `group-003919-e7b83522726c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/c-list/.github/workflows/ci.yml`

### Purpose
Defines repository CI orchestration via GitHub Actions, delegating actual build/test logic to a reusable external workflow (`bus1/cabuild`).

### Important Symbols / Configuration
- `name: Continuous Integration`
- Triggers:
  - `push`
  - `pull_request`
  - `schedule` with cron `0 0 * * *` (daily at 00:00 UTC)
- Jobs:
  - `ci-linux` (`name: Linux CI`)
    - `linux: true`, `m32: true`, `matrixmode: true`, `valgrind: true`
  - `ci-macos` (`name: MacOS CI`)
    - `linux: false`, `macos: true`
  - `ci-windows` (`name: Windows CI`)
    - `linux: false`, `windows: true`
- All jobs use:
  - `uses: bus1/cabuild/.github/workflows/ci-c-util.yml@v1`
  - `with.cabuild_ref: "v1"`

### Dependencies
- Hard dependency on external reusable workflow in `bus1/cabuild`.
- Implicit dependency on the behavior/inputs of `ci-c-util.yml` and what `cabuild_ref` controls.

### Integration Role
Acts as a thin CI entrypoint for cross-platform validation. It standardizes Linux/macOS/Windows execution while centralizing implementation in shared upstream CI logic.

### Risks
- Uses tag reference `@v1` (not immutable commit SHA): upstream tag movement could change CI behavior unexpectedly.
- External workflow availability/changes can break this repo’s CI.
- No local job steps here, so debugging requires tracing into upstream workflow.

### Study Notes
- This file is orchestration-only; deeper CI behavior lives in upstream `bus1/cabuild` workflow.
- Linux job is the most feature-heavy path (`m32`, `matrixmode`, `valgrind`), likely the main quality gate.

