# Research: sources/virtualization-containers/qemu/rust/hw/core/meson.build

Source group: `group-036596-fa3d12158b19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/rust/hw/core/Cargo.toml`

**Purpose**
Defines the Rust crate metadata and dependency graph for `hwcore`, a non-published internal crate providing Rust-side bindings/wrappers around QEMU `hw/core`.

**Important symbols/configuration**
- `[package]`
  - `name = "hwcore"`, `version = "0.1.0"`, `description` indicate an internal binding layer.
  - `resolver = "2"` enables modern Cargo feature resolution behavior.
  - `publish = false` prevents accidental crates.io publication.
- `*.workspace = true` keys centralize policy (authors, edition, license, rust-version, etc.) in workspace root.
- `[lints] workspace = true` enforces workspace-wide lint policy consistently.

**Dependencies**
- FFI/binding foundation: `glib-sys`, `hwcore-sys`.
- Macro/codegen support: `qemu_macros`.
- Internal infrastructure crates: `common`, `bql`, `qom`, `chardev`, `migration`, `util`.
- All non-`glib-sys` deps are local path/workspace crates, signaling tight in-repo coupling.

**Integration role**
Acts as the Cargo-side composition point for Rust hardware-core abstractions and cross-module integration with QEMU Rust subsystems (object model, migration, chardev, utilities, locking).

**Risks**
- Tight local path coupling can make refactors brittle across crate boundaries.
- FFI surface (`*-sys` crates) may hide ABI/unsafe drift if upstream C changes.
- Workspace-wide inherited settings can cause broad breakage if root policy changes.

**Study notes**
- Trace `hwcore-sys` to identify raw C APIs exposed and what `hwcore` wraps safely.
- Check how `qemu_macros` is used in `src/lib.rs` for registration/object glue patterns.
- Compare declared deps vs actual use to detect over-coupling.

---

## FILE: `sources/virtualization-containers/qemu/rust/hw/core/meson.build`

**Purpose**
Defines Meson/Ninja build integration for the same `hwcore` Rust library and its Rust integration test target inside QEMU’s Meson-based build system.

**Important symbols/configuration**
- `static_library('hwcore', 'src/lib.rs', ...)` builds Rust crate as static lib in Meson context.
- `override_options: ['rust_std=2021', 'build.rust_std=2021']` pins Rust edition/tooling mode at build-system level.
- `rust_abi: 'rust'` indicates Rust ABI linkage expectations.
- `link_with: [_bql_rs, _chardev_rs, _migration_rs, _qom_rs, _util_rs]` links sibling Rust static libs directly.
- `dependencies: [glib_sys_rs, qemu_macros, common_rs, hwcore_sys_rs]` captures external/build deps.
- `declare_dependency(...)` exports `hwcore_rs` for downstream Meson targets.
- Test target:
  - `test('rust-hwcore-rs-integration', executable(...tests/tests.rs...))`
  - `rust_args: ['--test']`, protocol `rust`, suite `['unit', 'rust']`
  - Runtime args force single-threaded execution (`--test-threads 1`) for determinism.

**Dependencies**
- Build artifacts from other Rust modules (`_bql_rs`, `_qom_rs`, etc.).
- Meson dependency objects (`glib_sys_rs`, `common_rs`, `hwcore_sys_rs`, plus downstream `hwcore` C-side dep in `declare_dependency`).

**Integration role**
Bridges Cargo-style crate structure into QEMU’s Meson build graph, ensuring Rust hw/core code is linkable by other Meson targets and validated by an integration test in the unified test suite.

**Risks**
- Dual build-definition drift: Cargo deps and Meson deps/link order can diverge.
- Rust standard/version mismatch risk if workspace/Cargo and Meson override options get out of sync.
- Single-threaded test mode may hide concurrency issues in CI.

**Study notes**
- Verify one-to-one mapping between `Cargo.toml` deps and Meson `dependencies/link_with`.
- Inspect `tests/tests.rs` for why serialized execution is required (global state, QEMU init order, BQL interactions).
- Check how `hwcore` C dep in `declare_dependency` is consumed by downstream mixed C/Rust targets.

