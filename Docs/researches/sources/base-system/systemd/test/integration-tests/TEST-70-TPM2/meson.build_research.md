# Research: sources/base-system/systemd/test/integration-tests/TEST-70-TPM2/meson.build

Source group: `group-009012-a66643653f3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-70-TPM2/meson.build`

### Purpose
Defines and registers the `TEST-70-TPM2` integration test variant in systemd’s Meson test matrix by extending a shared `integration_test_template` with TPM2-specific runtime requirements.

### Important symbols / configuration
- `integration_tests += [ ... ]`: appends one test definition to the global integration test list.
- `'name' : fs.name(meson.current_source_dir())`:
  - Derives test name from directory basename (`TEST-70-TPM2`), avoiding hardcoded duplication.
- `'configuration' : integration_test_template['configuration'] + { ... }`:
  - Extends baseline unit/job configuration.
  - `'wants'` and `'after'` are both augmented to include `tpm2.target` via string formatting:
    - `@0@ tpm2.target`.format(existing_value)
  - This preserves existing ordering/wants while forcing TPM2 target participation.
- `'vm' : true`: run in VM environment.
- `'firmware' : 'auto'`: firmware selection delegated to harness logic.
- `'tpm' : true`: explicitly requests TPM support/device in test environment.
- `'cmdline' : ... + ['systemd.default_device_timeout_sec=300']`:
  - Increases default device timeout to 300s, likely to reduce TPM/device init flakiness.

### Dependencies
- Meson built-ins: `meson.current_source_dir()`, `fs.name`, dict/list concatenation semantics.
- External/shared test harness variables:
  - `integration_tests`
  - `integration_test_template`
- Runtime dependency implied by config: `tpm2.target` and VM TPM provisioning.

### Integration role
Acts as a TPM2-enabled specialization of the generic integration test template so this test participates in the same framework but with explicit boot ordering and TPM availability constraints.

### Risks / fragility
- String-based augmentation of `'wants'`/`'after'` assumes base values are well-formed space-delimited unit lists.
- Reliance on `'firmware': 'auto'` may produce environment-dependent behavior.
- TPM initialization latency is mitigated (300s timeout), but long timeout can mask performance regressions and increase failure feedback time.

### Study notes
- Good example of minimal Meson test specialization pattern: inherit template, append deltas only.
- `tpm2.target` insertion in both `wants` and `after` suggests both activation and ordering are important for this scenario.
- Timeout tuning on kernel cmdline indicates known boot/device readiness sensitivity in TPM-backed VM tests.

