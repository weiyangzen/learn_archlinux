# Research: sources/base-system/systemd/test/integration-tests/TEST-85-NETWORK/meson.build

Source group: `group-009026-efa8266b2ee7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/integration-tests/TEST-85-NETWORK/meson.build`

**Purpose**
Defines a batch of systemd network integration test entries in Meson for `TEST-85-NETWORK`, generating one VM-backed integration test per Python testcase name.

**Important symbols / configuration**
- `name = fs.name(meson.current_source_dir())`
  - Derives suite/group name from directory basename; used in final test names.
- `foreach testcase : [ ... ]`
  - Canonical list of testcase selectors (e.g., `NetworkctlTests`, `NetworkdDHCPClientTests`, etc.).
- `integration_tests += [ integration_test_template + { ... } ]`
  - Appends per-test objects by extending a shared `integration_test_template` (defined externally).
- Per-test config overrides:
  - `'name' : '@0@-@1@'.format(name, testcase)` gives stable names like `TEST-85-NETWORK-NetworkctlTests`.
  - `'command' : '/usr/lib/systemd/tests/testdata/test-network/systemd-networkd-tests.py --no-journal'`
  - `'env' : ... + { 'TEST_MATCH_TESTCASE': testcase }` filters execution to one testcase inside the Python runner.
  - `'priority' : testcase == 'NetworkdDHCPClientTests' ? 10 : 0` boosts one known-important/slow/flaky case in scheduler ordering.
  - `'vm' : true` enforces VM execution context.

**Dependencies**
- Meson DSL features (`foreach`, dict merge via `+`, ternary operator).
- External variables/data from parent scope:
  - `integration_tests`
  - `integration_test_template`
  - likely `fs` helper module.
- Runtime dependency on `/usr/lib/systemd/tests/testdata/test-network/systemd-networkd-tests.py`.

**Integration role**
Acts as a registration layer between Meson’s integration-test framework and the Python networkd test harness, splitting one harness into many schedulable CI test entries while keeping a single command path and selecting behavior through env var `TEST_MATCH_TESTCASE`.

**Risks**
- Hardcoded absolute command path can break if testdata installation layout changes.
- Test discovery is manual; missing a testcase in the list means it will never be scheduled.
- Reliance on external template keys (`configuration.env`) can fail if template structure changes.
- `--no-journal` may reduce debugging detail for failures.

**Study notes**
- Track where `integration_test_template` is defined to understand defaults (timeouts, artifacts, env).
- Locate `systemd-networkd-tests.py` to map each `TEST_MATCH_TESTCASE` string to concrete test logic.
- Compare with other `TEST-*` Meson files to understand priority and VM policy conventions.

