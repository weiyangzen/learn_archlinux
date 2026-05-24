# Research: sources/base-system/systemd/test/integration-tests/TEST-32-OOMPOLICY/meson.build

Source group: `group-008977-ea13488884b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/integration-tests/TEST-32-OOMPOLICY/meson.build`

**Purpose**
- Registers the `TEST-32-OOMPOLICY` integration test in systemd’s Meson-based test suite.
- Specializes the shared integration test template for this test directory.

**Important symbols / configuration**
- `integration_tests += [...]`: appends one test definition to the global integration test list.
- `integration_test_template + { ... }`: clones/extends common test defaults.
- `'name' : fs.name(meson.current_source_dir())`:
  - Derives test name from the current directory basename (here, effectively `TEST-32-OOMPOLICY`).
- `'configuration' : integration_test_template['configuration'] + { 'memory-accounting' : 'yes' }`:
  - Merges base configuration and forces memory accounting on.
  - Critical for OOM-policy behavior testing, since OOM decisions rely on memory accounting data.
- `'vm' : true`:
  - Declares this test should run in VM-backed integration environment.

**Dependencies**
- Meson built-ins/modules: `meson.current_source_dir()`, `fs.name(...)`.
- Existing variables defined elsewhere in the test framework:
  - `integration_tests`
  - `integration_test_template`
- Systemd integration harness that interprets `configuration` keys like `memory-accounting`.

**Integration role**
- Acts as a per-test registration shim: minimal file that wires this test folder into the shared integration infrastructure.
- Ensures OOM-policy test executes with required runtime knobs (memory accounting, VM mode).

**Risks / caveats**
- If `memory-accounting` key semantics change upstream, test intent may silently drift.
- Name coupling to directory path means directory rename changes test identity.
- VM-only execution can increase runtime and infrastructure sensitivity.

**Study notes**
- Pattern indicates systemd keeps per-test `meson.build` files intentionally thin, delegating most behavior to a central template/harness.
- For related analysis, compare neighboring integration test `meson.build` files to see which config overrides are considered essential vs optional.

