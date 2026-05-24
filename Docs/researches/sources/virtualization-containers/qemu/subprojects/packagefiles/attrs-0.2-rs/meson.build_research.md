# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/attrs-0.2-rs/meson.build

Source group: `group-036657-df37627406e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/subprojects/packagefiles/attrs-0.2-rs/meson.build`

**Purpose**
- Defines a Meson Rust subproject for crate `attrs-0.2-rs` version `0.2.9`.
- Builds a static Rust library target `attrs` and exposes it as an overridable Meson dependency.

**Important symbols / configuration**
- `project(...)`:
  - Language: `rust`
  - Meson minimum: `>=1.5.0`
  - Version: `0.2.9`
  - License: `MIT OR Apache-2.0`
- Required subprojects:
  - `proc-macro2-1-rs`
  - `syn-2-rs`
- Resolved deps:
  - `proc_macro2_dep = dependency(..., native: true)`
  - `syn_dep = dependency(..., native: true)`
- Library target:
  - `_attrs_rs = static_library('attrs', files('src/lib.rs'), ...)`
  - `gnu_symbol_visibility: 'hidden'`
  - Rust edition forced via `override_options`: `rust_std=2021` and `build.rust_std=2021`
  - `rust_abi: 'rust'`
  - `rust_args: ['--cap-lints', 'allow']`
  - `native: true`
- Exported dependency:
  - `attrs_dep = declare_dependency(link_with: _attrs_rs)`
  - `meson.override_dependency('attrs-0.2-rs', attrs_dep, native: true)`

**Dependencies**
- Direct Rust ecosystem dependencies (through Meson subprojects): `proc-macro2` and `syn`.
- Both marked `native: true`, so they are built for the build machine toolchain context.

**Integration role**
- Acts as a vendored/packagefile bridge so other Meson subprojects can request `dependency('attrs-0.2-rs', native: true)` and get this local static library.
- `override_dependency` ensures dependency resolution is pinned to this subproject implementation instead of system/global sources.

**Risks / maintenance concerns**
- `--cap-lints allow` can hide warnings that would otherwise catch issues early.
- Tight coupling to Rust 2021 edition may conflict if parent build expectations differ.
- Native-only build means it is not configured for target-machine linking paths in cross-compilation flows (appropriate only if truly build-time use).
- Version pinning (`0.2.9`) may drift from upstream security/bugfix releases.

**Study notes**
- Confirm where `attrs-0.2-rs` is consumed in QEMU’s Meson graph to verify `native: true` is intentional.
- Check if hidden symbols + static linking are required by policy or just default hardening.
- Review sibling packagefiles for consistent Rust edition/lint policy handling.

