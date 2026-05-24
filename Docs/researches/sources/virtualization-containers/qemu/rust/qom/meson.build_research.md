# Research: sources/virtualization-containers/qemu/rust/qom/meson.build

Source group: `group-036606-206e48b24e61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/rust/qom/Cargo.toml`

### Purpose
Defines the Rust crate metadata and Rust-side dependency graph for the `qom` bindings crate (`Rust bindings for QEMU/QOM`), with publishing disabled (`publish = false`) and workspace-shared package settings.

### Important symbols/configuration
- Package identity:
  - `name = "qom"`, `version = "0.1.0"`, `resolver = "2"`.
- Workspace-inherited metadata:
  - `authors`, `edition`, `homepage`, `license`, `repository`, `rust-version`.
- Local path dependencies:
  - `common`, `bql`, `migration`, `qemu_macros`, `util`, `qom-sys`.
- Workspace dependency:
  - `glib-sys.workspace = true`.
- Lints:
  - `workspace = true` (enforces shared lint policy).

### Dependencies
- Internal Rust crates (path-based) suggest tight coupling to adjacent QEMU Rust modules.
- `qom-sys` indicates low-level FFI bindings layer beneath this safe/ergonomic layer.
- `glib-sys` implies dependence on GLib C ABI types/APIs.

### Integration role
Acts as the Rust package manifest for the QOM Rust layer, sitting above `qom-sys` and alongside other QEMU Rust crates (`bql`, `migration`, `util`) in one workspace-coordinated build/lint ecosystem.

### Risks
- Version/ABI drift risk between `qom` and `qom-sys` if bindings regenerate or C-side APIs change.
- Path dependency tightness can make refactors across sibling crates high-impact.
- Workspace-inherited settings reduce duplication but can hide crate-local constraints.

### Study notes
- Compare this dependency list with Meson’s Rust target deps to confirm parity.
- Inspect `src/lib.rs` for which of these crates are API-surface-critical vs implementation-only.
- Check workspace lint config to understand enforced unsafe/FFI conventions.

---

## FILE: `sources/virtualization-containers/qemu/rust/qom/meson.build`

### Purpose
Defines Meson build targets for the Rust `qom` static library and its doctest execution wiring inside QEMU’s Meson-driven build.

### Important symbols/configuration
- `_qom_rs = static_library('qom', 'src/lib.rs', ...)`
  - Links with Rust libs: `_bql_rs`, `_migration_rs`.
  - Declares dependencies: `common_rs`, `glib_sys_rs`, `qemu_macros`, `qom_sys_rs`.
- `qom_rs = declare_dependency(...)`
  - Re-exports link/dependency set for downstream Meson targets.
  - Adds dependencies `qom` and `qemuutil` (Meson targets defined elsewhere).
- `rust.doctest('rust-qom-rs-doctests', ...)`
  - Doctests run in suite `['doc', 'rust']`.
  - Comment notes doctests behave like integration tests and require C object files, so CI routing differs from lightweight `check`.

### Dependencies
Bridges Rust artifacts and C-side build artifacts in Meson:
- Rust crates as Meson deps (`*_rs` targets).
- C/QEMU libs (`qom`, `qemuutil`) required for linked doctest/runtime behavior.

### Integration role
This is the build-system contract that makes the Rust `qom` crate consumable within the larger QEMU Meson graph, including test orchestration aligned with CI stage semantics.

### Risks
- Cargo vs Meson dependency drift (crate compiles via Cargo metadata but fails in Meson integration, or vice versa).
- Doctest fragility due to cross-language link requirements and CI suite placement.
- Hidden coupling to externally defined Meson targets (`qom`, `qemuutil`, `*_rs`).

### Study notes
- Verify mapping between Cargo deps and Meson deps (`util` appears in Cargo but not explicit here; may be transitively resolved elsewhere).
- Trace where `qom`, `qemuutil`, and `qom_sys_rs` are declared to understand full link chain.
- Review CI definitions for `doc`/`rust` suites to confirm doctest coverage expectations.

