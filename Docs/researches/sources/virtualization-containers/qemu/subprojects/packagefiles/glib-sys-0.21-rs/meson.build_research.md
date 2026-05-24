# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/glib-sys-0.21-rs/meson.build

Source group: `group-036664-cc2a51ec985f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/subprojects/packagefiles/glib-sys-0.21-rs/meson.build`

### Purpose
Meson build definition for QEMU’s vendored `glib-sys` Rust package (`0.21.2`). It compiles the Rust FFI crate as a static library and exposes it as a Meson dependency override so other subprojects can resolve it consistently.

### Important symbols / configuration
- `project('glib-sys-0.21-rs', 'rust', ...)`
  - Rust-only project, requires Meson `>=1.5.0`.
  - Metadata: version `0.21.2`, license `MIT`.
- `subproject('libc-0.2-rs', required: true)` + `dependency('libc-0.2-rs')`
  - Hard requirement on vendored Rust `libc` crate.
- `_glib_sys_rs = static_library('glib_sys', files('src/lib.rs'), ...)`
  - Builds from `src/lib.rs`.
  - `gnu_symbol_visibility: 'hidden'` minimizes exported native symbols.
  - Forces Rust edition 2021 via `override_options`.
  - `rust_abi: 'rust'`.
  - `rust_args`:
    - `--cap-lints allow` suppresses lint failures from upstream crate code.
    - Enables multiple GLib version cfg features: `v2_58` through `v2_66`.
- `glib_sys_dep = declare_dependency(link_with: _glib_sys_rs)`
- `meson.override_dependency('glib-sys-0.21-rs', glib_sys_dep)`
  - Makes this local build artifact satisfy dependency lookups for that crate name.

### Dependencies
- Direct: `libc-0.2-rs`.
- Implicit/runtime-link expectation: GLib itself (not linked here by design; comment says QEMU targets already have it).

### Integration role in repo
Acts as packaging glue between Rust crate semantics and Meson dependency resolution inside QEMU’s subproject tree. It ensures downstream Meson targets can depend on `glib-sys-0.21-rs` without fetching externally and with fixed feature flags aligned to expected GLib API levels.

### Risks / caveats
- `--cap-lints allow` can hide meaningful warnings during upgrades.
- Feature set is hardcoded; mismatch with actual GLib headers/libs could cause cfg/API skew.
- GLib link omission relies on broader QEMU build assumptions; reuse outside that context may fail.
- `rust_abi: 'rust'` is non-stable across compiler boundaries in general (acceptable here since it is internal/static usage).

### Study notes
- Check consumers that call `dependency('glib-sys-0.21-rs')` to confirm override usage path.
- Compare enabled cfg features with the corresponding `glib-sys` crate release notes when bumping versions.
- Verify where GLib native linkage is introduced in top-level QEMU Meson files to confirm this file’s assumption.

