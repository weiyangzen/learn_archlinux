# Research: sources/graphics/mesa/subprojects/packagefiles/pest_meta-2-rs/meson.build

Source group: `group-021865-6a007f838cbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/subprojects/packagefiles/pest_meta-2-rs/meson.build`

- **Purpose**
  - Defines a Meson Rust subproject for crate `pest_meta` version `2.8.0`, built as a static library and exposed as a Meson dependency object for other subprojects.

- **Important symbols / configuration**
  - `project(...)`: Rust project metadata, license (`MIT OR Apache-2.0`), Meson minimum `>=1.7.0`.
  - `once_cell = subproject('once_cell-1-rs').get_variable('lib')`
  - `pest = subproject('pest-2-rs').get_variable('lib')`
  - `lib = static_library('pest_meta', 'src/lib.rs', ...)`
  - `override_options`: forces Rust 2021 edition for both normal/build contexts; sets `warning_level=0` (warnings suppressed in this build unit).
  - `rust_abi : 'rust'`: Rust ABI linkage.
  - `native : true`: built for the build machine (important in cross-build contexts).
  - `deb_pest_meta = declare_dependency(link_with : [lib, once_cell, pest])`: exported dependency bundle.

- **Dependencies**
  - Internal Meson subprojects: `once_cell-1-rs`, `pest-2-rs`.
  - No system libraries are declared directly here; linkage is through these Rust subproject artifacts.

- **Integration role**
  - Acts as a packagefile shim that makes `pest_meta` consumable in the larger Mesa/subprojects build graph via `deb_pest_meta`.
  - Bundles direct and transitive link requirements (`pest_meta`, `once_cell`, `pest`) for downstream Meson targets.

- **Risks / maintenance concerns**
  - `warning_level=0` can hide build-quality signals.
  - `native : true` can be incorrect if target-side artifact is expected in some cross-compilation flows.
  - Tight version pinning (`2.8.0`) may drift from upstream crate ecosystem compatibility.

- **Study notes**
  - Confirm where `deb_pest_meta` is consumed to verify host-vs-target intent.
  - Check sibling packagefiles for consistent Rust edition and warning policy.
  - If debugging link/build issues, inspect `get_variable('lib')` exports from `once_cell-1-rs` and `pest-2-rs` first.

