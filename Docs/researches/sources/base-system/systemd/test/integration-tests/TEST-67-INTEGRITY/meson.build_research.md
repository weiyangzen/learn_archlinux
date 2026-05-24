# Research: sources/base-system/systemd/test/integration-tests/TEST-67-INTEGRITY/meson.build

Source group: `group-009009-99c4ccca81ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-67-INTEGRITY/meson.build`

### Purpose
Registers this directory as an integration test case in systemd’s Meson test aggregation.

### Important symbols / configuration
- `integration_tests += [...]`: appends one test descriptor to the global integration test list.
- `integration_test_template + { ... }`: clones/extends a shared test template with per-test overrides.
- `'name': fs.name(meson.current_source_dir())`: test name is derived from the current directory basename (likely `TEST-67-INTEGRITY`).
- `'vm': true`: marks this test as requiring/running in a VM environment.

### Dependencies
- Meson built-ins/modules:
  - `meson.current_source_dir()`
  - `fs.name(...)` (Meson `fs` module)
- External build context expected:
  - `integration_tests` list must already exist.
  - `integration_test_template` must already be defined.

### Integration role
This file is a minimal per-test registration node: it plugs this test folder into the broader integration-test framework and signals VM-backed execution behavior.

### Risks / caveats
- Name coupling to directory basename: renaming the folder changes the test identifier.
- Hidden contract on globals (`integration_tests`, `integration_test_template`): breakage if upstream meson structure changes.
- `vm: true` can increase runtime/resource needs and may fail in environments without VM support.

### Study notes
- Trace where `integration_test_template` is defined to understand default fields inherited here.
- Inspect the parent integration-test Meson logic to see how `vm` alters scheduling/execution.
- Compare sibling `TEST-*` `meson.build` files to identify optional overrides beyond this minimal pattern.

