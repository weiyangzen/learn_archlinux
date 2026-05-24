# Research: sources/base-system/systemd/test/integration-tests/TEST-36-NUMAPOLICY/meson.build

Source group: `group-008980-0cea6c44fa4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-36-NUMAPOLICY/meson.build`

### Purpose
Registers the `TEST-36-NUMAPOLICY` integration test into systemd’s Meson-driven integration test list.

### Important Symbols / Configuration
- `integration_tests += [...]`
  - Appends a new test definition to the global integration test collection.
- `integration_test_template + { ... }`
  - Reuses a shared test template, then overrides/adds fields.
- `'name' : fs.name(meson.current_source_dir())`
  - Derives test name from the current source directory basename, avoiding hardcoded test names.
- `'vm' : true`
  - Marks this test to run in VM-backed mode.

### Dependencies
- Relies on Meson built-ins/modules:
  - `meson.current_source_dir()`
  - `fs.name(...)`
- Relies on build context symbols defined elsewhere:
  - `integration_tests`
  - `integration_test_template`

### Integration Role
Acts as the per-test registration stub for this integration test directory. It connects local test assets to the higher-level test execution framework through template-based metadata.

### Risks / Fragility
- Implicit naming: renaming directory changes test name automatically, which may affect CI filters or references.
- Hidden coupling: assumes `integration_test_template` and `integration_tests` are correctly initialized upstream.
- VM requirement may increase runtime/cost and can fail in constrained CI environments.

### Study Notes
- This file contains registration metadata only; test behavior is defined in sibling test scripts/config.
- Template-plus-delta pattern is standard in systemd integration tests and minimizes duplication.
- Useful anchor when tracing why/when a specific integration test is discovered by Meson.

