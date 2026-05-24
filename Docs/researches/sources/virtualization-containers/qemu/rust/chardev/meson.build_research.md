# Research: sources/virtualization-containers/qemu/rust/chardev/meson.build

Source group: `group-036588-0d1821691e7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/rust/chardev/Cargo.toml`

### Purpose
Defines the Rust crate metadata and dependency graph for the `chardev` crate, which provides Rust-side bindings/integration for QEMU character device functionality.

### Important symbols and configuration
- `name = "chardev"`, `version = "0.1.0"`, `publish = false`: internal crate, not intended for crates.io publishing.
- `description = "Rust bindings for QEMU/chardev"`: indicates FFI/binding-oriented scope.
- `resolver = "2"`: uses modern Cargo feature resolution (important in mixed workspace dependency trees).
- `*.workspace = true` fields: centralizes authorship, edition, licensing, repository, and MSRV policy at workspace level.
- `[lints] workspace = true`: lint policy inherited globally, helping consistency across QEMU Rust crates.

### Dependencies
- External/system-facing: `glib-sys` (workspace-managed FFI to GLib).
- Local crates:
  - `chardev-sys`: low-level bindings layer (`../bindings/chardev-sys`).
  - `common`, `bql`, `migration`, `qom`, `util`: shared QEMU Rust infrastructure crates.

### Integration role
Acts as the high-level Rust chardev layer sitting above `chardev-sys`, while integrating with broader QEMU Rust subsystems (QOM object model, migration, BQL/locking, utility/common infrastructure).

### Risks
- Tight coupling to workspace policy (`edition`, `rust-version`, lints) can break builds if workspace config shifts.
- Relative path dependencies require repository layout stability.
- FFI boundary risk via `glib-sys` and `chardev-sys` (ABI/version mismatch concerns).

### Study notes
- Next files to inspect for behavior: `src/lib.rs` and `../bindings/chardev-sys` API surface.
- Confirm how `bql` and `migration` are used to understand thread-safety and VM-state semantics in chardev operations.

## FILE: `sources/virtualization-containers/qemu/rust/chardev/meson.build`

### Purpose
Build-system declaration for compiling the Rust `chardev` component as a static library within QEMU’s Meson-driven build.

### Important symbols and configuration
- `_chardev_rs = static_library('chardev', 'src/lib.rs', ...)`: compiles Rust entrypoint `src/lib.rs` into a static lib target.
- `link_with: [_bql_rs, _migration_rs, _qom_rs, _util_rs]`: explicit static linkage to related Rust subsystem libs.
- `dependencies: [glib_sys_rs, common_rs, qemu_macros, chardev_sys_rs]`: build-time/compile-time dependency wiring.
- `chardev_rs = declare_dependency(...)`: exposes reusable Meson dependency object for downstream targets, including `chardev` and `qemuutil`.

### Dependencies
- Rust static libs: `_bql_rs`, `_migration_rs`, `_qom_rs`, `_util_rs`.
- Declared deps: `glib_sys_rs`, `common_rs`, `qemu_macros`, `chardev_sys_rs`.
- Additional integration deps in exported object: `chardev`, `qemuutil`.

### Integration role
Bridges Cargo-defined crate logic into QEMU’s Meson orchestration, ensuring Rust chardev code is linkable by other QEMU components through `chardev_rs`.

### Risks
- Build graph drift risk if Cargo deps and Meson deps diverge.
- Static link order/link composition issues can surface when upstream target names or dependency sets change.
- Mixed Rust/C dependency management increases fragility around toolchain and ABI expectations.

### Study notes
- Compare Meson dependency list with `Cargo.toml` for parity checks.
- Trace consumers of `chardev_rs` in Meson files to map runtime integration points.

