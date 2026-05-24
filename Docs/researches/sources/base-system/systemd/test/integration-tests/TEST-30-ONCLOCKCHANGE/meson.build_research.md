# Research: sources/base-system/systemd/test/integration-tests/TEST-30-ONCLOCKCHANGE/meson.build

Source group: `group-008974-74c1d39c546e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/integration-tests/TEST-30-ONCLOCKCHANGE/meson.build`

**Purpose**
- Registers the `TEST-30-ONCLOCKCHANGE` integration test directory with systemd’s Meson-driven integration test suite.
- Marks this test to run in a VM-based environment.

**Important symbols / configuration**
- `integration_tests += [...]`
  - Appends one test definition to the global integration test list.
- `integration_test_template + { ... }`
  - Reuses common integration test defaults, then overrides selected fields.
- `'name' : fs.name(meson.current_source_dir())`
  - Derives the test name from the current source directory basename (here effectively `TEST-30-ONCLOCKCHANGE`).
- `'vm' : true`
  - Explicitly requires VM execution for this test.

**Dependencies**
- Relies on Meson built-ins:
  - `meson.current_source_dir()`
- Relies on Meson filesystem module object `fs`:
  - `fs.name(...)`
- Relies on surrounding test framework variables defined elsewhere:
  - `integration_tests`
  - `integration_test_template`

**Integration role**
- Serves as the per-test registration stub tying this test directory into the larger systemd integration-test orchestration.
- Ensures the test inherits standardized behavior while opting into VM mode, which is often necessary for clock/time-change behavior validation.

**Risks / caveats**
- Implicit naming from directory path means renaming the directory changes the registered test name, potentially affecting filters, CI expectations, or documentation.
- VM requirement can increase runtime and infra requirements; failures may be environment-related rather than purely functional.

**Study notes**
- This file is intentionally minimal: it does not define test logic, only metadata/registration.
- To fully understand behavior, inspect:
  - the parent/common Meson files that define `integration_test_template`
  - this test directory’s runtime scripts/assets that implement on-clock-change assertions.

