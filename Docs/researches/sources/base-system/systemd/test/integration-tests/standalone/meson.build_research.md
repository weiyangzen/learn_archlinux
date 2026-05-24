# Research: sources/base-system/systemd/test/integration-tests/standalone/meson.build

Source group: `group-009033-e0af15a85217`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/standalone/meson.build`

### Purpose
Standalone Meson entrypoint for running systemd integration tests via `mkosi` without installing broader project dependencies. It sets up a minimal test project and then delegates into an `integration-tests` subdir.

### Important Symbols / Configuration
- `project('systemd-testsuite', ...)`
  - Declares a separate Meson project for test execution.
  - `license: 'LGPLv2+'`
  - `default_options: ['warning_level=2']`
  - `meson_version: '>= 0.62.0'`
- `fs = import('fs')`
  - Imports Meson filesystem module (not used in this snippet directly).
- `mkosi = find_program('mkosi', required : true)`
  - Hard requirement: test harness expects `mkosi` available in PATH.
- `subdir('integration-tests')`
  - Includes actual test definitions.
  - Comment explains a symlink workaround because Meson forbids `..` in `subdir()` paths.

### Dependencies
- External tool: `mkosi` (required).
- Meson build system, version `>= 0.62.0`.
- A symlinked directory layout expected for `integration-tests` inclusion.

### Integration Role
Acts as a wrapper Meson project specifically for test execution in boxed/mkosi environments (`meson setup`, `meson test` flow shown in comments). It bridges standalone test invocation to the shared integration test definitions.

### Risks / Fragility
- Symlink trick for path constraints is brittle if directory layout changes.
- Hard dependency on `mkosi`; missing binary causes immediate configuration failure.
- `fs` import appears unused here; could indicate dead config or usage in included files only.

### Study Notes
- Validate where the `integration-tests` symlink is created and maintained.
- Check included `integration-tests` subdir for actual test targets and mkosi coupling.
- Confirm whether `fs` is intentionally retained (future-proofing/shared conventions) or removable.

