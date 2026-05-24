# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/proc-macro2-1-rs/meson.build

Source group: `group-036670-4b2f0e5d715b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/subprojects/packagefiles/proc-macro2-1-rs/meson.build`

### Purpose
Defines a Meson Rust subproject packaging `proc-macro2` (`version: 1.0.95`) as a native static library and exposes it as an overridable Meson dependency for other build components.

### Important symbols / configuration
- `project('proc-macro2-1-rs', 'rust', ...)`
  - Rust-only project, requires Meson `>=1.5.0`.
  - License metadata: `MIT OR Apache-2.0`.
- `subproject('unicode-ident-1-rs', required: true)`
  - Hard requirement on sibling Rust package.
- `unicode_ident_dep = dependency('unicode-ident-1-rs', native: true)`
  - Dependency resolved for build machine (`native` context).
- `_proc_macro2_rs = static_library('proc_macro2', files('src/lib.rs'), ...)`
  - Builds static Rust lib from `src/lib.rs`.
  - `gnu_symbol_visibility: 'hidden'`.
  - Forces Rust 2021 via `override_options`.
  - `rust_abi: 'rust'`.
  - Custom `rust_args` define feature/capability cfg flags:
    - `feature="proc-macro"`
    - `no_literal_byte_character`
    - `no_literal_c_string`
    - `no_source_text`
    - `wrap_proc_macro`
    - plus `--cap-lints allow` (suppresses lint failures).
  - Declares dependency on `unicode_ident_dep`.
  - `native: true` (build for host toolchain side).
- `proc_macro2_dep = declare_dependency(link_with: _proc_macro2_rs)`
- `meson.override_dependency('proc-macro2-1-rs', proc_macro2_dep, native: true)`
  - Registers canonical dependency replacement for consumers requesting `proc-macro2-1-rs`.

### Dependencies
- Direct: `unicode-ident-1-rs` subproject/dependency.
- Toolchain: Rust compiler with 2021 edition support; Meson Rust backend behavior for static libs.

### Integration role
Acts as a vendored/packagefile shim so Meson-based builds (here under QEMU `subprojects/packagefiles`) can consume `proc-macro2` through Meson dependency resolution instead of Cargo-native dependency management.

### Risks / caveats
- `--cap-lints allow` can hide upstream warnings that might indicate future breakage.
- Hardcoded cfg flags may diverge from upstream crate feature evolution.
- `native: true` means this artifact is for build-machine usage; misuse in target context could cause cross-build confusion.
- Hidden symbol visibility may affect assumptions if downstream expects exported symbols (less likely for Rust static usage, but worth noting).

### Study notes
- Verify how/where `dependency('proc-macro2-1-rs', native: true)` is consumed in the parent project to confirm host-vs-target intent.
- Compare cfg flags here with upstream `proc-macro2` build logic to detect packaging drift.
- Inspect `unicode-ident-1-rs` packagefile for matching edition/ABI assumptions.

