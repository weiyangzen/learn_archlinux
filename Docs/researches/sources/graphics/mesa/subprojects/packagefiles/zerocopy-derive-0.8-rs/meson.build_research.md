# Research: sources/graphics/mesa/subprojects/packagefiles/zerocopy-derive-0.8-rs/meson.build

Source group: `group-021880-81f7259f7d97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/subprojects/packagefiles/zerocopy-derive-0.8-rs/meson.build`

### Purpose
Meson build definition for packaging the Rust procedural macro crate `zerocopy-derive` (version `0.8.13`) inside Mesa’s vendored/subproject ecosystem. It exposes the proc-macro as a Meson dependency for downstream Rust crates in the tree.

### Important symbols / configuration
- `project('zerocopy-derive', 'rust', ...)`
  - Declares crate metadata and build requirements.
  - `meson_version : '>= 1.7.0'` enforces newer Meson features.
  - Multi-license string: `MIT OR Apache-2.0 OR BSD 2-Clause`.
- Subproject library bindings:
  - `syn = subproject('syn-2-rs').get_variable('lib')`
  - `quote = subproject('quote-1-rs').get_variable('lib')`
  - `proc_macro2 = subproject('proc-macro2-1-rs').get_variable('lib')`
- `rust.proc_macro(...)`:
  - Builds proc-macro target `zerocopy_derive` from `src/lib.rs`.
  - Forces Rust edition via `override_options`: `rust_std=2021` and `build.rust_std=2021`.
  - `warning_level=0` suppresses warnings at Meson level.
  - `link_with` wires macro crate to parsing/quoting dependencies.
- `dep_zerocopy_derive = declare_dependency(link_with : [lib])`
  - Public dependency handle for other Meson targets.

### Dependencies
Direct Rust subprojects:
- `syn-2-rs`
- `quote-1-rs`
- `proc-macro2-1-rs`

Build-system dependency:
- Meson Rust module (`import('rust')`) with proc-macro support.

### Integration role
Acts as the Meson adapter layer converting a Rust proc-macro crate into a consumable Meson dependency (`dep_zerocopy_derive`) used by other vendored Rust components (likely `zerocopy` itself or crates deriving its traits).

### Risks / caveats
- Tight coupling to exact subproject names (`syn-2-rs`, etc.); rename/version drift breaks resolution.
- `warning_level=0` can hide diagnostics during upgrades.
- Rust 2021 is hard-pinned; future edition moves require coordinated updates across dependent packagefiles.
- Meson minimum version constraint may fail on older distro toolchains.

### Study notes
- Verify where `dep_zerocopy_derive` is consumed to understand full derive-macro flow.
- Compare with sibling `*-rs/meson.build` packagefiles for consistent option patterns.
- During upgrades, check compatibility matrix among `syn`, `quote`, `proc_macro2`, and `zerocopy-derive` versions.

