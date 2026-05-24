# Research: sources/base-system/systemd/test/integration-tests/TEST-07-PID1/meson.build

Source group: `group-008953-b715c4af7990`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/test/integration-tests/TEST-07-PID1/meson.build`

### Purpose
Defines one integration test entry for the `TEST-07-PID1` directory by extending a shared `integration_test_template` in Meson. It customizes service behavior specifically for this test case.

### Important symbols / configuration
- `integration_tests += [ ... ]`: Appends this test definition to the global integration test list.
- `integration_test_template + { ... }`: Uses template inheritance/merge to avoid redefining common test defaults.
- `'name' : fs.name(meson.current_source_dir())`:
  - Test name is derived from the current source directory name.
- `'configuration' : integration_test_template['configuration'] + { ... }`:
  - Extends base config rather than replacing it.
- Service overrides under `'service'`:
  - `NotifyAccess = all`
  - `ExecStop = bash -c 'kill -SEGV $$$$'` (explicit crash signal on stop; linked to issue comment)
  - `RemainAfterExit = yes`
  - `TimeoutStopSec = 270s`

### Dependencies
- Meson built-ins:
  - `meson.current_source_dir()`
  - `fs.name()`
- Pre-existing project symbols:
  - `integration_tests`
  - `integration_test_template`
- Runtime tool implied by config:
  - `bash` for `ExecStop` command.

### Integration role
This file contributes a specialized PID1 integration test configuration into the broader systemd integration test suite. It reuses common harness defaults while injecting stop/notify semantics needed for this scenario.

### Risks / edge cases
- `ExecStop` intentionally sends `SIGSEGV`; behavior may be brittle across environments or masking unrelated failures.
- Long `TimeoutStopSec` (`270s`) can slow failing CI jobs.
- `NotifyAccess=all` broadens notification surface; could hide stricter-notify issues.
- Reliance on `bash` in stop command assumes shell availability in test environment.

### Study notes
- The pattern here is “template + targeted override”; track this style across other test dirs for consistency.
- The embedded issue reference (`systemd/systemd#2691`) is key for historical rationale of the crash-on-stop behavior.
- For debugging failures, focus first on stop-phase behavior and timeout interactions.

