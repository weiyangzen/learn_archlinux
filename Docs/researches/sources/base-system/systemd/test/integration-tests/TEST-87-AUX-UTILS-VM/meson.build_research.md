# Research: sources/base-system/systemd/test/integration-tests/TEST-87-AUX-UTILS-VM/meson.build

Source group: `group-009028-a04dedc37751`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/integration-tests/TEST-87-AUX-UTILS-VM/meson.build`

**Purpose**
- Registers a VM-only integration test suite for auxiliary utilities.
- Explicitly separates VM-specific aux tests from container-based aux tests (noted as `TEST-74-AUX-UTILS`).

**Important symbols / configuration**
- `integration_tests += [ ... ]`: appends one test definition to the global integration test list.
- `integration_test_template + { ... }`: extends a shared template with suite-specific overrides.
- `'name' : fs.name(meson.current_source_dir())`: derives test name from current directory basename, coupling identity to directory naming.
- `'storage': 'persistent'`: requests persistent storage behavior for this test environment.
- `'coredump-exclude-regex' : '/(test-usr-dump|test-dump|test-stacktrace(-not)?-symbolized|bash)$'`: filters out selected binaries from coredump handling/collection.
- `'vm' : true`: forces VM execution path.
- `'firmware' : 'auto'`: lets framework auto-select firmware mode.

**Dependencies**
- Meson built-ins: `meson.current_source_dir()`, `fs.name(...)`.
- Upstream test harness variables/objects expected to exist: `integration_tests`, `integration_test_template`.
- Systemd integration test infrastructure that understands keys like `storage`, `vm`, `firmware`, and coredump filtering.

**Integration role**
- Acts as a manifest fragment that wires this directory into the broader systemd integration test matrix.
- Ensures this test group runs under VM semantics with persistent state and tailored coredump noise suppression.

**Risks / maintenance concerns**
- Name stability risk: renaming the directory changes test name automatically.
- Regex risk: over-broad exclusion may hide relevant crashes; under-broad may add noise.
- Persistent storage can introduce state-leak/flakiness if tests assume clean environment.

**Study notes**
- Compare with `TEST-74-AUX-UTILS` to understand VM vs container split and shared coverage boundaries.
- Trace where `integration_test_template` is defined to confirm default behaviors overridden here.
- Validate how coredump exclusion is consumed in the harness (match semantics and anchoring).

