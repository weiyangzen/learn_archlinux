# Research: sources/base-system/systemd/test/integration-tests/TEST-09-REBOOT/meson.build

Source group: `group-008957-d1c7090e65d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-09-REBOOT/meson.build`

### Purpose
Defines one systemd integration test entry for the `TEST-09-REBOOT` suite in Meson, registering it into the global `integration_tests` list with reboot-specific runtime settings.

### Important symbols / configuration
- `integration_tests += [ ... ]`: appends this test definition to the shared integration test registry.
- `integration_test_template + { ... }`: clones/extends a common test template with per-test overrides.
- `'name' : fs.name(meson.current_source_dir())`:
  - Derives test name from the current directory name (`TEST-09-REBOOT`), avoiding hardcoded duplication.
- `'storage' : 'persistent'`:
  - Requests persistent backing storage, likely required to validate reboot behavior across boot cycles.
- `'firmware' : 'auto'`:
  - Explicitly avoids forcing `'linux'` firmware due to known intermittent reboot hangs.
  - Comment indicates fallback behavior on non-UEFI architectures.

### Dependencies
- Meson built-ins/utilities:
  - `meson.current_source_dir()`
  - `fs.name(...)`
- Project-scoped build variables:
  - `integration_tests`
  - `integration_test_template`
- Indirect dependency on test harness semantics for accepted keys (`name`, `storage`, `firmware`).

### Integration role
This file is a per-test registration node in systemd’s integration-test build graph. It does not implement test logic itself; it configures how the harness instantiates and runs the reboot test image/VM.

### Risks / edge cases
- The documented firmware hang suggests known flakiness/instability in one backend (`linux` firmware path).
- `'auto'` may introduce environment-dependent behavior (different firmware selected by architecture/platform), which can reduce strict reproducibility across CI targets.
- If directory renaming occurs, auto-derived `name` changes automatically, potentially affecting filters or expectations keyed by test name.

### Study notes
- Follow the definition of `integration_test_template` to understand default fields and merge behavior.
- Check harness docs/code for exact semantics of `'firmware': 'auto'` and fallback order.
- Review neighboring `TEST-*` `meson.build` files to compare storage/firmware choices and identify reboot-specific constraints.

