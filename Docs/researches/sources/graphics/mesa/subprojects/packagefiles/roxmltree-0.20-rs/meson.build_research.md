# Research: sources/graphics/mesa/subprojects/packagefiles/roxmltree-0.20-rs/meson.build

Source group: `group-021869-d002f5d4f062`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/subprojects/packagefiles/roxmltree-0.20-rs/meson.build`

### Purpose
Meson build definition for vendoring/building the Rust crate `roxmltree` (version `0.20.0`) as a static library and exposing it as a Meson dependency for other Mesa subprojects.

### Important symbols / configuration
- `project('roxmltree', 'rust', ...)`
  - Declares a Rust-only Meson project.
  - Metadata:
    - `version: '0.20.0'`
    - `license: 'MIT OR Apache-2.0'`
    - `meson_version: '>= 1.7.0'`
- `lib = static_library(...)`
  - Target name: `roxmltree`
  - Source: `src/lib.rs`
  - `override_options`:
    - `rust_std=2021`
    - `build.rust_std=2021`
    - `warning_level=0` (suppresses warnings)
  - `rust_abi: 'rust'` (Rust ABI, not C ABI)
  - `native: true` (builds for build machine, not target machine)
- `dep_roxmltree = declare_dependency(link_with : [lib])`
  - Exposes link dependency handle for consumers.

### Dependencies
- Requires Meson with Rust language support (`>=1.7.0`).
- No external library deps declared in this file; only local static Rust target is wired.

### Integration role
- Acts as a packagefile/subproject bridge so Mesa’s Meson graph can depend on `roxmltree` via `dep_roxmltree`.
- `native: true` suggests this is intended for host-side tooling/components during build, not cross-target runtime artifacts.

### Risks / caveats
- `warning_level=0` can hide useful diagnostics during upgrades or toolchain changes.
- `rust_abi: 'rust'` limits interoperability to Rust consumers unless extra FFI layers exist elsewhere.
- `native: true` can be a cross-compilation pitfall if a consumer expected target-arch artifact.
- Hard-pinned crate version (`0.20.0`) may lag upstream fixes/security updates unless maintained.

### Study notes
- If tracing usage, search for `dep_roxmltree` references in parent Meson files to identify actual consumers.
- Verify whether host-only build intent (`native: true`) is consistent with all use sites, especially in cross builds.
- Check whether this packagefile mirrors upstream crate layout (`src/lib.rs`) without local patches.

