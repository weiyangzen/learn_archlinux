# Research: sources/base-system/systemd/test/integration-tests/TEST-86-MULTI-PROFILE-UKI/meson.build

Source group: `group-009027-4370308568e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-86-MULTI-PROFILE-UKI/meson.build`

### Purpose
Registers the `TEST-86-MULTI-PROFILE-UKI` integration test in Meson by appending a configured test descriptor to `integration_tests`.

### Important symbols / configuration
- `integration_tests += [ ... ]`  
  Adds one test entry to the global integration test list.
- `integration_test_template + { ... }`  
  Starts from shared defaults, then overrides/extends selected fields.
- `'name': fs.name(meson.current_source_dir())`  
  Derives test name from the directory basename (keeps naming aligned with folder).
- `'storage': 'persistent'`  
  Requests persistent VM storage mode for this test.
- `'vm': true`  
  Marks this as a VM-based integration test.
- `'firmware': 'auto'`  
  Lets harness select firmware automatically.
- `'tpm': true`  
  Requires TPM support in the test environment.
- `'cmdline': integration_test_template['cmdline'] + ['systemd.default_device_timeout_sec=300']`  
  Extends default kernel/systemd cmdline with a longer device timeout.

### Dependencies
- Meson language/runtime.
- `fs.name()` and `meson.current_source_dir()` APIs.
- Existing `integration_test_template` structure (must include `cmdline` key).
- Integration harness features for VM, firmware auto-selection, persistent storage, and TPM emulation/provisioning.

### Integration role
This file is a test registration point: it wires this specific test directory into the broader systemd integration test matrix with VM+TPM settings and a timeout tweak likely intended to stabilize slow device discovery paths.

### Risks / caveats
- `systemd.default_device_timeout_sec=300` can hide real boot/device issues by waiting longer, and increases failure latency.
- `'firmware': 'auto'` may introduce environment-dependent behavior.
- `'tpm': true` can cause skips/failures on hosts/CI without compatible TPM virtualization.
- Heavy reliance on inherited template means upstream template changes can silently alter this test.

### Study notes
- This snippet only defines test metadata; it does not show test logic.
- Next files to inspect for full behavior: shared integration template definition and this test directory’s scripts/assertions.

