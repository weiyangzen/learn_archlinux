# Research: sources/graphics/mesa/subprojects/packagefiles/cfg-if-1-rs/meson.build

Source group: `group-021853-4769343e0e5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/subprojects/packagefiles/cfg-if-1-rs/meson.build`

### Purpose
Defines a Meson subproject that builds the Rust crate `cfg-if` (v1.0.0) as a static Rust library for use inside the Mesa build tree.

### Important symbols / configuration
- `project('cfg-if', 'rust', version: '1.0.0', license: 'MIT OR Apache-2.0', meson_version: '>= 1.7.0')`
  - Declares crate metadata and enforces Meson minimum version.
- `lib = static_library('cfg_if', 'src/lib.rs', ...)`
  - Builds `src/lib.rs` into a static Rust library target named `cfg_if`.
  - `override_options`:
    - `rust_std=2018`
    - `build.rust_std=2018`
    - `warning_level=0`
  - `rust_abi: 'rust'` keeps Rust ABI (not C ABI).
- `dep_cfg_if = declare_dependency(link_with: [lib])`
  - Exposes a Meson dependency object other targets can consume.

### Dependencies
- Build-system dependency: Meson `>= 1.7.0`.
- Language/toolchain dependency: Rust compiler with 2018 edition support.
- No external crate dependencies are declared in this file.

### Integration role
Acts as a packaged vendored build definition under Mesa’s `subprojects/packagefiles`, providing a reusable Meson dependency (`dep_cfg_if`) for Rust components that need `cfg-if`.

### Risks / caveats
- `warning_level=0` suppresses warnings, which may hide portability or future-compatibility issues.
- Fixed Rust edition (2018) can become a maintenance constraint if surrounding code/tooling moves to newer editions.
- `rust_abi='rust'` means this target is intended for Rust-to-Rust linkage, not stable C FFI boundaries.

### Study notes
- This file is purely build wiring; behavior of `cfg-if` itself is in `src/lib.rs`.
- Key follow-up for integration tracing: search where `dep_cfg_if` is consumed in parent Meson files.

