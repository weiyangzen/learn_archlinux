# Research: sources/virtualization-containers/qemu/rust/bindings/qom-sys/meson.build

Source group: `group-036581-733949054885`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/rust/bindings/qom-sys/Cargo.toml`

- **Purpose**: Defines the `qom-sys` crate as low-level Rust FFI bindings for QEMU QOM; not publishable to crates.io (`publish = false`).
- **Important symbols/config**:
  - Package identity: `name = "qom-sys"`, `version = "0.1.0"`.
  - Workspace-inherited metadata: authors/edition/homepage/license/repository/rust-version.
  - Library entrypoint: `[lib] path = "lib.rs"`.
  - Bindgen hint: `[package.metadata.bindgen] header = "wrapper.h"`.
- **Dependencies**:
  - `glib-sys` from workspace.
  - Local `util-sys` path dependency (`../util-sys`).
- **Integration role**: Shared crate in QEMU’s Rust bindings tree, coordinated with Meson and workspace-level policy/lints.
- **Risks**:
  - Tight coupling to workspace config and local path layout.
  - Bindgen behavior depends on external tooling reading `package.metadata.bindgen`.
- **Study notes**: Track this as a sys crate boundary (raw ABI layer), not an ownership-safe wrapper layer.

---

## FILE: `sources/virtualization-containers/qemu/rust/bindings/qom-sys/build.rs`

- **Purpose**: During Cargo build, locate Meson-generated `bindings.inc.rs` and symlink it into Cargo `OUT_DIR` so `lib.rs` can include it.
- **Important symbols/config**:
  - `main() -> Result<()>`: orchestration point.
  - Env vars: `MESON_BUILD_ROOT`, `OUT_DIR`, `CARGO_MANIFEST_DIR`.
  - `get_rust_subdir(path: &str) -> Option<&str>`: derives subtree path beginning after `"/rust"`.
  - Emits `cargo:rerun-if-changed=build.rs`.
- **Dependencies**: Rust std (`env`, `Path`, `remove_file`, platform symlink APIs).
- **Integration role**: Bridge between Meson-generated artifacts and direct Cargo workflows (`make clippy/rustfmt/rustdoc` guidance is embedded in errors).
- **Risks**:
  - Hard failure if `MESON_BUILD_ROOT` missing or generated bindings absent.
  - `get_rust_subdir` searches for literal `"/rust"`; path-shape assumptions may be brittle.
  - Symlink creation/removal can be platform-policy sensitive (notably Windows symlink permissions).
- **Study notes**: Key file for understanding how non-Meson Cargo invocations are still wired to Meson outputs.

---

## FILE: `sources/virtualization-containers/qemu/rust/bindings/qom-sys/lib.rs`

- **Purpose**: Exposes generated C bindings and related imported C types to Rust; keeps generated-code lint noise suppressed.
- **Important symbols/config**:
  - Large crate-level `#![allow(...)]` list for bindgen/FFI patterns.
  - Imports external ABI types: `glib_sys::{GHashTable, GHashTableIter, GSList}` and `util_sys::{Error, QDict, QObject, Visitor}`.
  - Conditional include:
    - `#[cfg(MESON)] include!("bindings.inc.rs");`
    - `#[cfg(not(MESON))] include!(concat!(env!("OUT_DIR"), "/bindings.inc.rs"));`
  - `unsafe impl Send for TypeInfo {}` and `unsafe impl Sync for TypeInfo {}`.
- **Dependencies**: Generated `bindings.inc.rs`, `glib-sys`, `util-sys`.
- **Integration role**: Core FFI surface consumed by higher-level Rust components interacting with QOM.
- **Risks**:
  - Unsafe thread-trait impls for `TypeInfo` rely on external correctness assumptions.
  - Broad lint suppression can hide non-generated issues if hand-written code grows.
  - Build correctness depends on proper `MESON` cfg and generated file availability.
- **Study notes**: Distinguish generated symbols from manual additions (`Send/Sync` impls are manual and high-scrutiny).

---

## FILE: `sources/virtualization-containers/qemu/rust/bindings/qom-sys/meson.build`

- **Purpose**: Meson pipeline for generating Rust bindgen output and compiling `qom-sys` as a Rust static library.
- **Important symbols/config**:
  - `rust.bindgen(...)` with `bindgen_args_common + bindgen_args_data['qom-sys'].split()`.
  - `static_library('qom_sys', structured_sources(['lib.rs', _bindgen_qom_rs]), ...)`.
  - Rust standard pinned via `override_options: ['rust_std=2021', 'build.rust_std=2021']`.
  - Exports dependency via `declare_dependency(link_with: [_qom_sys_rs])`.
- **Dependencies**: `glib_sys_rs`, `util_sys_rs`, shared bindgen args/kwargs variables.
- **Integration role**: Authoritative build path for in-tree QEMU builds; provides `qom_sys_rs` for downstream Meson targets.
- **Risks**:
  - Relies on externally defined Meson variables (`bindgen_args_*`, `bindgen_kwargs`).
  - Argument splitting by whitespace can be fragile if args require quoting semantics.
- **Study notes**: Compare with `build.rs` to understand dual build entrypoints (Meson-native vs Cargo-side bridge).

---

## FILE: `sources/virtualization-containers/qemu/rust/bindings/qom-sys/wrapper.h`

- **Purpose**: Bindgen input header controlling what C surface is visible to Rust FFI generation.
- **Important symbols/config**:
  - Forward declarations for opaque types:
    - `typedef struct Object Object;`
    - `typedef struct ObjectClass ObjectClass;`
  - Includes:
    - `qemu/osdep.h`
    - `qom/object.h`
  - Comment explicitly states `include/qemu/typedefs.h` is blocked and needed opaque symbols are declared locally.
- **Dependencies**: QEMU C headers and their include-order expectations.
- **Integration role**: Curates bindgen scope and avoids problematic typedef exposure while preserving required ABI types.
- **Risks**:
  - If upstream C headers change type definitions/order, wrapper may drift and break bindings.
  - Opaque-forward-declare strategy can mask needed layout details if later code expects concrete struct fields.
- **Study notes**: This is the first place to inspect when bindgen output unexpectedly changes or misses symbols.

