# Research: sources/virtualization-containers/qemu/rust/tests/meson.build

Source group: `group-036610-49c52153852a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/rust/tests/Cargo.toml`

### Purpose
Defines the Rust crate used for QEMU integration tests (`name = "tests"`), with workspace-inherited metadata and local path dependencies on internal Rust modules.

### Important symbols / configuration
- `resolver = "2"`: uses Cargo feature resolver v2 (more precise feature unification behavior).
- `publish = false`: prevents accidental publication of this test crate.
- Workspace-inherited fields:
  - `authors`, `edition`, `homepage`, `license`, `repository`, `rust-version`.
- `[lints] workspace = true`: enforces workspace-level lint policy for tests too.

### Dependencies
All dependencies are local path crates, indicating tight coupling to in-repo QEMU Rust components:
- `common`, `chardev`, `hwcore`, `migration`, `util`, `bql`, `qom`, `system`.

### Integration role
Acts as the Cargo-side aggregator crate for cross-module integration testing. It pulls together core runtime/model crates (`qom`, `system`, `hwcore`) plus infra/helpers (`common`, `util`, `bql`, `migration`, `chardev`) so tests can exercise interactions rather than isolated units.

### Risks
- Heavy path-based internal coupling can make tests fragile during refactors (crate rename/path move breaks immediately).
- Workspace-inherited lint/edition/rust-version can cause test breakage when workspace policy tightens.
- No explicit external dependency pinning here; behavior is dominated by local crate evolution.

### Study notes
- This file is mostly policy/composition, not test logic.
- To understand real coverage, inspect `tests/` Rust files and dependency crate public APIs used by those tests.

---

## `sources/virtualization-containers/qemu/rust/tests/meson.build`

### Purpose
Registers and configures the Rust integration test target in QEMU’s Meson test system.

### Important symbols / configuration
- `test('rust-integration', executable(...))`: defines a Meson test named `rust-integration`.
- Test source: `files('tests/vmstate_tests.rs')`.
- `rust_args: ['--test']`: compiles as a Rust test harness.
- Runtime args:
  - `--test --test-threads 1 --format pretty`
  - forces single-threaded execution and pretty output.
- `protocol: 'rust'`: Meson treats output as Rust test protocol.
- `suite: ['unit', 'rust']`: categorized under both `unit` and `rust`.

### Dependencies
Meson-level linked deps are listed as:
- `bql_rs`, `common_rs`, `util_rs`, `migration_rs`, `qom_rs`.

Notably, this is a subset of Cargo dependencies in `Cargo.toml` (e.g., `chardev`, `hwcore`, `system` are not listed here), suggesting either:
- indirect usage from selected crates/tests, or
- split build wiring where only needed Meson targets are explicitly linked.

### Integration role
Bridges Rust tests into QEMU’s broader Meson-driven CI/test orchestration. It controls execution semantics (single-threaded, formatting, suite tags) and ensures Rust integration tests participate in standard test runs.

### Risks
- Divergence risk between Cargo dependency graph and Meson dependency list can create confusing build/test failures.
- `--test-threads 1` avoids concurrency issues but may hide data races only visible under parallel execution.
- Single test source (`vmstate_tests.rs`) suggests narrow entrypoint; coverage breadth depends on what that file includes.

### Study notes
- Cross-check Meson `*_rs` dependency definitions upstream to map exact linked crates.
- Inspect `tests/vmstate_tests.rs` to confirm why single-thread execution is required and what integration paths are exercised.

