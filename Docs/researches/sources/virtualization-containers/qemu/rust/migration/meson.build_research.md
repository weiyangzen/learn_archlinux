# Research: sources/virtualization-containers/qemu/rust/migration/meson.build

Source group: `group-036602-c6fbe6a41736`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/rust/migration/Cargo.toml`

**Purpose**
Defines the Rust crate metadata and dependency graph for QEMU’s `migration` Rust bindings crate.

**Important symbols/configuration**
- `name = "migration"`, `version = "0.1.0"`, `publish = false`: internal crate, not intended for crates.io.
- `resolver = "2"`: modern Cargo feature resolution behavior.
- `*.workspace = true` fields: inherits authors/edition/license/repo/rust-version from workspace-wide policy.
- `[lints] workspace = true`: lint rules are centrally enforced.

**Dependencies**
- Local path crates: `bql`, `common`, `qemu_macros`, `util`, `migration-sys`.
- Workspace dependency: `glib-sys`.
- `migration-sys` strongly suggests FFI/bindings layer to C migration APIs; this crate likely wraps safer higher-level Rust APIs around it.

**Integration role**
- Sits between low-level bindings (`migration-sys`) and higher-level Rust usage in QEMU Rust modules.
- Reuses shared Rust infrastructure (`common`, `util`) and likely QMP/BQL-related helpers.

**Risks**
- Tight coupling to relative path layout; refactors can break build resolution.
- FFI surface (`migration-sys`, `glib-sys`) implies ABI/version-synchronization risk with C side.
- Workspace-inherited settings can hide crate-local constraints if workspace policy changes.

**Study notes**
- Next files to inspect for behavior: `src/lib.rs` and `bindings/migration-sys`.
- Confirm whether `qemu_macros` introduces generated APIs or unsafe wrappers relevant to migration safety.


## FILE: `sources/virtualization-containers/qemu/rust/migration/meson.build`

**Purpose**
Builds the Rust `migration` static library via Meson and wires it into QEMU’s mixed Rust/C build and test pipeline.

**Important symbols/configuration**
- `_migration_rs = static_library('migration', 'src/lib.rs', ...)`: core Rust library target.
- `link_with: [_util_rs, _bql_rs]`: direct Rust static link dependencies.
- `dependencies: [common_rs, glib_sys_rs, qemu_macros, migration_sys_rs]`: Meson dependency wiring for external/FFI/shared crates.
- `migration_rs = declare_dependency(...)`: exported dependency bundle for downstream targets.
- `rust.doctest(... suite: ['doc', 'rust'])`: doctests intentionally separated into CI suite needing C object files.

**Dependencies**
- Internal Rust components: util, bql, common.
- FFI/system layer: glib sys bindings and migration sys bindings.
- Build-system-level deps include `migration` and `qemuutil` in `declare_dependency`, indicating linkage with broader QEMU libs.

**Integration role**
- Connects Cargo-style crate code into Meson’s project-wide artifact graph.
- Ensures doctests run in an environment close to integration tests, not lightweight Rust-only checks.

**Risks**
- Naming ambiguity: `migration` appears both as Rust library name and a Meson dependency token; can confuse maintenance if identifiers collide conceptually.
- Doctest runtime dependency on C objects increases CI fragility and may hide failures if only “check” jobs run.
- Mixed `link_with` and `dependencies` wiring can produce subtle link-order or missing-symbol issues during refactors.

**Study notes**
- Verify what Meson variable `migration` refers to (likely a predeclared C-side dependency).
- Check CI config to ensure `doc/rust` suite is consistently executed in build jobs.
- Compare this Meson pattern with sibling Rust modules for consistency and future refactor safety.

