# Research: sources/base-system/systemd/test/integration-tests/TEST-17-UDEV/deny-list-ubuntu-ci-ppc64el

Source group: `group-008963-bb2aec73498f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/integration-tests/TEST-17-UDEV/deny-list-ubuntu-ci-ppc64el`

**Purpose**
- Architecture-specific deny-list file for Ubuntu CI on `ppc64el` for this integration test suite.

**Important symbols / configuration**
- File is currently empty (no entries).

**Dependencies**
- Consumed by whatever CI/test harness logic reads `deny-list-*` files for skip/deny behavior.
- No direct code-level dependencies visible in this snippet.

**Integration role**
- Acts as a policy override point: if populated, it would suppress known-failing/flaky cases on this architecture.
- Empty state implies no architecture-specific denies are currently defined here.

**Risks**
- Ambiguity: an empty file can mean “no known issues” or “not yet curated.”
- If CI expects explicit deny entries for intermittent `ppc64el` failures, lack of entries may cause unstable pipelines.

**Study notes**
- Verify where deny-list parsing happens and exact entry format.
- Check neighboring deny-list files (other architectures/distros) to understand intended usage and maintenance patterns.


### `sources/base-system/systemd/test/integration-tests/TEST-17-UDEV/meson.build`

**Purpose**
- Registers `TEST-17-UDEV` as an integration test in Meson with VM execution and coredump filtering.

**Important symbols / configuration**
- `integration_tests += [ ... ]`: appends one test definition.
- `integration_test_template + { ... }`: extends common test template.
- `'name': fs.name(meson.current_source_dir())`: derives test name from directory basename (`TEST-17-UDEV`).
- `'vm': true`: forces VM-based execution.
- `'coredump-exclude-regex': '/(coreutils|gnusleep|sleep|udevadm)$'`: excludes matching executables from coredump-based failure handling/reporting.

**Dependencies**
- Meson functions/modules: `fs.name`, `meson.current_source_dir()`.
- Upstream variables supplied elsewhere: `integration_tests`, `integration_test_template`.
- Runtime dependency on VM-capable integration-test harness.

**Integration role**
- Hooks this directory into systemd’s broader integration-test matrix.
- Uses shared template for consistency while adding UDEV-specific execution/reporting behavior.

**Risks**
- Regex may hide relevant crashes if failures involve `udevadm` or wrapped `sleep` binaries.
- Name derivation ties identity to directory name; renames can silently alter test identifiers in CI/history.
- VM-only execution may increase runtime and infrastructure sensitivity.

**Study notes**
- Locate definition of `integration_test_template` to confirm inherited defaults (timeouts, artifacts, retry policy).
- Review why each binary is excluded from coredump handling; confirm it is still justified for current failures.

