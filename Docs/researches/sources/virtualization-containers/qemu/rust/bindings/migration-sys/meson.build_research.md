# Research: sources/virtualization-containers/qemu/rust/bindings/migration-sys/meson.build

Source group: `group-036580-3fea1586c682`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/rust/bindings/migration-sys/Cargo.toml`
- **Purpose:** Defines the `migration-sys` crate as low-level Rust FFI bindings for QEMU migration APIs.
- **Important config/symbols:** `publish = false`; workspace-inherited metadata/lints; `[package.metadata.bindgen]` points to `wrapper.h`, enumerates `bitfield-enum` (`MigrationPolicy`, `MigrationPriority`, `VMStateFlags`), and blocklists RAM vmstate registration functions.
- **Dependencies:** `glib-sys` (workspace), local `common`, local `util-sys`.
- **Integration role:** Packaging contract between Rust bindings code and QEMU’s Meson/bindgen generation flow.
- **Risks:** Blocklisted functions mean API surface is intentionally incomplete; downstream code must not assume full vmstate function coverage.
- **Study notes:** Track how `bindgen_args_data['migration-sys']` in Meson aligns with this metadata, especially enum handling and function exclusions.

### FILE: `sources/virtualization-containers/qemu/rust/bindings/migration-sys/build.rs`
- **Purpose:** Cargo build script that locates generated `bindings.inc.rs` in Meson build output and symlinks it into Cargo `OUT_DIR`.
- **Important config/symbols:** Requires `MESON_BUILD_ROOT`; `get_rust_subdir()` extracts path suffix after `/rust`; emits `cargo:rerun-if-changed=build.rs`.
- **Dependencies:** std env/fs/path, platform-specific `symlink_file` (`unix`/`windows`).
- **Integration role:** Bridges Meson-generated bindings into Cargo builds (especially non-Meson direct cargo workflows using meson devenv).
- **Risks:** Hard dependency on `MESON_BUILD_ROOT`; path parsing assumes `/rust` exists; symlink behavior can differ on Windows permissions/policies.
- **Study notes:** Verify call sites/build modes where `#[cfg(MESON)]` is set vs unset, and ensure generated file path conventions remain stable.

### FILE: `sources/virtualization-containers/qemu/rust/bindings/migration-sys/lib.rs`
- **Purpose:** Exposes generated migration FFI bindings and adds Rust-side trait impls/helpers for VMState types.
- **Important symbols/configuration:** 
  - Global `#![allow(...)]` for bindgen/FFI-heavy lint suppression.
  - Conditional include: direct `bindings.inc.rs` under `MESON`, otherwise from `OUT_DIR`.
  - `unsafe impl Send/Sync` for `VMStateDescription`, `VMStateField`, `VMStateInfo`.
  - `Default` for `VMStateFlags` as `0`; `Zeroable` impls for key structs/flags.
  - `VMStateFlagsExt::VMS_VARRAY_FLAGS` aggregate constant.
  - Builder-style const methods on `VMStateField`: `with_version_id`, `with_array_flag`, `with_pointer_flag`, `with_varray_flag_unchecked`, `with_varray_flag`.
- **Dependencies:** `common::Zeroable`; `util_sys::{Error, JSONWriter, QEMUFile}` plus generated bindgen symbols.
- **Integration role:** Thin FFI crate plus ergonomics/safety-ish helpers used by higher-level migration Rust code.
- **Risks:** `unsafe Send/Sync` relies on external invariants; helper methods use `assert!` in const fns (misuse can panic during const eval/runtime); bitflag manipulation correctness is critical for migration ABI/state layout.
- **Study notes:** Confirm whether imported `Error/JSONWriter/QEMUFile` are used via generated bindings; if not, this may be intentional for type references from bindgen output.

### FILE: `sources/virtualization-containers/qemu/rust/bindings/migration-sys/meson.build`
- **Purpose:** Meson recipe to generate Rust bindings via `rust.bindgen` and build `migration_sys` static Rust library.
- **Important config/symbols:** Uses `bindgen_args_common + bindgen_args_data['migration-sys']`; `structured_sources(['lib.rs', _bindgen_migration_rs])`; forces Rust 2021 (`rust_std` and `build.rust_std`); exports `migration_sys_rs` dependency.
- **Dependencies:** `glib_sys_rs`, `common_rs`, `util_sys_rs`.
- **Integration role:** Primary build-system integration for QEMU tree; produces consumable dependency for other Meson Rust targets.
- **Risks:** Any mismatch between Meson bindgen args and Cargo metadata can cause divergent bindings across build paths.
- **Study notes:** Compare `bindgen_args_data['migration-sys']` with Cargo `[package.metadata.bindgen]` to understand source-of-truth precedence.

### FILE: `sources/virtualization-containers/qemu/rust/bindings/migration-sys/wrapper.h`
- **Purpose:** Minimal bindgen input header for migration bindings generation.
- **Important symbols/configuration:** Includes `qemu/osdep.h` and `migration/vmstate.h`.
- **Dependencies:** QEMU C headers and their transitive includes/macros.
- **Integration role:** Defines the C API/type frontier bindgen sees for this crate.
- **Risks:** Header/include-order sensitivity and macro environment from `osdep.h` can change generated Rust output.
- **Study notes:** For binding diffs, first inspect changes in `vmstate.h` or compile defines affecting this wrapper before debugging Rust-side issues.

