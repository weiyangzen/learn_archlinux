# Research: sources/base-system/systemd/test/integration-tests/TEST-66-DEVICE-ISOLATION/meson.build

Source group: `group-009007-cb95e94f5199`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/integration-tests/TEST-66-DEVICE-ISOLATION/meson.build`

**Purpose**
- Registers the `TEST-66-DEVICE-ISOLATION` integration test in systemd’s Meson-based test suite.
- Uses a shared template pattern so this test inherits common integration-test defaults while overriding a few fields.

**Important symbols / configuration**
- `integration_tests += [ ... ]`: Appends one test descriptor to the global integration test list.
- `integration_test_template + { ... }`: Merges test-specific keys into a common template object.
- `'name' : fs.name(meson.current_source_dir())`: Derives test name from current directory basename (here effectively `TEST-66-DEVICE-ISOLATION`), avoiding hardcoded duplication.
- `'vm' : true`: Marks this test to run in a VM environment (likely required for device-isolation semantics).

**Dependencies**
- Relies on Meson built-ins:
  - `meson.current_source_dir()`
  - `fs.name(...)`
- Relies on externally defined build variables in surrounding build graph:
  - `integration_tests`
  - `integration_test_template`

**Integration role**
- Acts as the per-test registration shim connecting this test directory into the broader systemd integration harness.
- The VM flag influences test execution backend/scheduling in CI or local integration runners.

**Risks / caveats**
- Implicit naming via directory basename can break discoverability if directory is renamed unexpectedly.
- Correct behavior depends on template merge semantics and upstream defaults in `integration_test_template`; changes there can alter this test’s runtime behavior without local edits.
- `vm: true` increases runtime/infra requirements; may fail in environments lacking VM support.

**Study notes**
- To understand full runtime behavior, inspect where `integration_test_template` is defined and consumed (test launcher logic, timeout/retry defaults, VM provisioning).
- Compare sibling `TEST-*` `meson.build` files to identify which fields are commonly overridden versus inherited.

