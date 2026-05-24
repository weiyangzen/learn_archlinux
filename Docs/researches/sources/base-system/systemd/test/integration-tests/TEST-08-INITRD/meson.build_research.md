# Research: sources/base-system/systemd/test/integration-tests/TEST-08-INITRD/meson.build

Source group: `group-008956-d49aae4df1c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-08-INITRD/meson.build`

### Purpose
Defines one integration test entry for the `TEST-08-INITRD` suite in systemd’s Meson test metadata, specializing the shared `integration_test_template` for an initrd-focused boot scenario.

### Important Symbols / Configuration
- `integration_tests += [ ... ]`  
  Appends a new test definition to the global integration test list.
- `integration_test_template + { ... }`  
  Merges overrides into a common template (inherits default test behavior, then customizes fields).
- `'name' : fs.name(meson.current_source_dir())`  
  Derives test name from current directory basename, keeping naming tied to folder layout.
- `'cmdline' : integration_test_template['cmdline'] + [ ... ]`  
  Extends kernel command line with:
  - `rd.systemd.wants=initrd-run-mount.service`
  - `rd.systemd.wants=initrd-run-initramfs.service`
  These force specific initrd units to be wanted during early boot.
- `'exit-code' : 124`  
  Expected process/test exit status is fixed to `124`.
- `'vm' : true`  
  Test must run in VM context.
- `'firmware' : 'linux'`  
  Selects Linux firmware/boot mode variant in the integration harness.

### Dependencies
- Meson built-ins and objects:
  - `meson.current_source_dir()`
  - `fs.name(...)`
- Predefined harness variables (from surrounding test framework):
  - `integration_tests`
  - `integration_test_template`
- systemd initrd unit handling for `rd.systemd.wants=...` kernel arguments.

### Integration Role
Acts as a declarative registration point connecting this test directory to the broader systemd integration-test runner, ensuring an initrd boot path with explicit wanted services is exercised under VM + linux firmware settings.

### Risks / Fragility
- Hard-coded `exit-code: 124` can become stale if harness semantics or service behavior changes.
- Name derivation from directory ties test identity to path stability (renames may affect reports/selectors).
- Reliance on specific unit names (`initrd-run-mount.service`, `initrd-run-initramfs.service`) makes test sensitive to unit renames/removal.

### Study Notes
- To understand full behavior, inspect:
  - definition of `integration_test_template`
  - test payload/scripts under `TEST-08-INITRD`
  - harness logic that interprets `vm`, `firmware`, and exit-code expectations.

