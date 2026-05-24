# Research: sources/base-system/systemd/test/integration-tests/TEST-82-SOFTREBOOT/meson.build

Source group: `group-009024-11d8008bfc8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/integration-tests/TEST-82-SOFTREBOOT/meson.build`

**Purpose**
- Registers the `TEST-82-SOFTREBOOT` integration test in systemd’s Meson-based test list.
- Builds the test definition by extending `integration_test_template` with test-specific runtime/service overrides.

**Important symbols / configuration**
- `integration_tests += [ ... ]`: appends one test descriptor.
- `'name' : fs.name(meson.current_source_dir())`: derives test name from directory name (keeps name aligned with folder).
- `'configuration'`: deep-merges template config with overrides:
  - `unit.DefaultDependencies = 'no'`
  - `service.FileDescriptorStoreMax = '3'`
  - `service.NotifyAccess = 'all'`
- `'cmdline' : ['systemd.set_credential=kernelcmdlinecred:uff']`: injects a kernel command line credential for the test VM.
- `'storage' : 'persistent'`: requests persistent storage across test lifecycle.
- `'vm' : true`: test must run in VM mode.

**Dependencies**
- Meson built-ins and modules: `meson.current_source_dir()`, `fs.name(...)`.
- Predefined `integration_test_template` structure and expected keys (`configuration.unit`, `configuration.service`).
- Systemd integration test harness that interprets `cmdline`, `storage`, `vm`, and unit/service fragments.

**Integration role**
- Acts as the declarative wiring layer between this test directory and the global integration test suite.
- Encodes soft-reboot-relevant service/unit behavior via override knobs rather than standalone scripting in this file.

**Risks / fragility**
- Assumes template schema stability; key-path changes in `integration_test_template` can silently break merges.
- `DefaultDependencies=no` can alter ordering assumptions and make failures timing/ordering-sensitive.
- Persistent storage may allow cross-boot/cross-phase state effects, increasing flake risk if cleanup is imperfect.
- Kernel cmdline credentials may surface in logs/debug output if not handled carefully in surrounding test logic.

**Study notes**
- Trace where `integration_test_template` is defined to understand baseline unit/service fields and merge semantics.
- Compare sibling `TEST-*` Meson files to see common patterns for `cmdline`, VM constraints, and persistent storage usage.
- Review this test’s runtime unit/service files to connect these Meson overrides to observed soft-reboot assertions.

