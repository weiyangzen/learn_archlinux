# Research: sources/base-system/systemd/test/integration-tests/TEST-18-FAILUREACTION/meson.build

Source group: `group-008964-7b6dac2ef271`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-18-FAILUREACTION/meson.build`

### Purpose
Defines registration of the `TEST-18-FAILUREACTION` integration test in systemd’s Meson-based test suite by appending a test descriptor to `integration_tests`.

### Important symbols / configuration
- `integration_tests += [ ... ]`: adds one test entry to the global integration-test list.
- `integration_test_template + { ... }`: starts from shared defaults and overrides selected fields.
- `'name' : fs.name(meson.current_source_dir())`:
  - Test name is derived from the directory basename (here, effectively `TEST-18-FAILUREACTION`).
  - Keeps naming consistent with folder-based test layout.
- `'firmware' : 'auto'`:
  - Explicit firmware mode override.
  - Inline comment notes a known intermittent hang on reboot with `'linux'` firmware.
  - `'auto'` is used to allow fallback on non-UEFI architectures.

### Dependencies
- Meson built-ins/modules used here:
  - `meson.current_source_dir()`
  - `fs.name(...)`
- Relies on externally defined build variables/objects:
  - `integration_tests`
  - `integration_test_template`

### Integration role
This file is a per-test registration fragment in the integration test tree. It contributes metadata used by higher-level Meson logic to discover and run this specific test with adjusted firmware behavior.

### Risks / caveats
- Existing instability is documented: reboot can hang with `'linux'` firmware.
- Using `'auto'` may improve portability, but can introduce environment-dependent behavior (test may run under different firmware paths across architectures/runners).

### Study notes
- Track where `integration_test_template` is defined to understand inherited defaults (timeouts, VM settings, etc.).
- Compare nearby `TEST-*` meson files to see when firmware is pinned vs auto-selected.
- If debugging flaky behavior, inspect CI/runtime platform firmware selection and reboot paths first.

