# Research: sources/base-system/systemd/test/integration-tests/TEST-25-IMPORT/meson.build

Source group: `group-008971-9519c818c8b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/integration-tests/TEST-25-IMPORT/meson.build`

**Purpose**
- Registers integration test `TEST-25-IMPORT` into systemd’s integration test list.
- Overrides default test template behavior for sync suppression due to `tar` syscall behavior.

**Important symbols / configuration**
- `integration_tests += [...]`: appends a test definition to global integration test set.
- `integration_test_template + { ... }`: clones/extends shared test defaults.
- `'name' : fs.name(meson.current_source_dir())`: derives test name from directory basename (`TEST-25-IMPORT`), avoiding hardcoded duplication.
- `'suppress-sync' : false`: explicitly disables sync suppression for this test.

**Dependencies**
- Meson build DSL and helpers:
  - `meson.current_source_dir()`
  - `fs.name(...)`
- Predefined project variables:
  - `integration_tests`
  - `integration_test_template`
- Runtime/system context implied by comment:
  - `systemd-nspawn` sync suppression behavior
  - `tar` using `openat2()` without `openat()` fallback in newer versions

**Integration role**
- Acts as per-test metadata glue between integration harness defaults and this specific test’s syscall/runtime requirements.
- Ensures this test runs with compatibility settings distinct from blanket suppression policies.

**Risks / fragility**
- Behavior tied to external `tar` implementation details (`openat2` usage); future tar/systemd changes may invalidate this override.
- If harness defaults or key names (`suppress-sync`) change, this test may silently misconfigure.
- Directory-derived naming is convenient but can break expectations if directory renamed without coordinated references.

**Study notes**
- Investigate where `suppress-sync` is consumed in systemd test tooling (likely nspawn invocation path) to understand exact effect.
- Compare with other integration tests that toggle `suppress-sync` to infer policy patterns.
- Track when/why `openat2` filtering exists in nspawn and whether fallback support has changed upstream.

