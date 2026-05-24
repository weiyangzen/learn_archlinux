# Research: sources/graphics/mesa/subprojects/packagefiles/pest_derive-2-rs/meson.build

Source group: `group-021863-16b51b655897`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/subprojects/packagefiles/pest_derive-2-rs/meson.build`

### Purpose
Defines a Meson subproject that builds the Rust procedural macro crate `pest_derive` (version `2.8.0`) and exposes it as a Meson dependency for other Rust targets in the larger build graph.

### Important symbols and configuration
- `project(...)`
  - Name: `pest_derive`
  - Language: `rust`
  - Version: `2.8.0`
  - License: `MIT OR Apache-2.0`
  - Requires Meson `>= 1.7.0`
- `pest = subproject('pest-2-rs').get_variable('lib')`
- `pest_generator = subproject('pest_generator-2-rs').get_variable('lib')`
  - Pulls `lib` outputs from sibling subprojects.
- `rust = import('rust')`
  - Enables Meson Rust module features.
- `lib = rust.proc_macro(...)`
  - Builds procedural macro target `pest_derive` from `src/lib.rs`.
  - `override_options`: forces Rust 2021 edition for target and build scripts; suppresses warnings via `warning_level=0`.
  - `link_with`: explicitly links `pest` and `pest_generator`.
- `dep_pest_derive = declare_dependency(...)`
  - Exposes a dependency object including `lib`, `pest`, and `pest_generator`.

### Dependencies
- Internal Meson subprojects:
  - `pest-2-rs`
  - `pest_generator-2-rs`
- Meson Rust module (`import('rust')`), specifically `rust.proc_macro`.

### Integration role
Acts as packaging glue in Mesa’s vendored/subproject ecosystem so downstream Rust code can depend on `dep_pest_derive` without manually wiring `pest` and `pest_generator`. It centralizes edition/options for this crate within Meson.

### Risks / gotchas
- `warning_level=0` may hide useful diagnostics during maintenance.
- Tight coupling to `get_variable('lib')` contract in sibling subprojects; renaming/export changes there can break this file.
- Hard-pinning Rust edition (`2021`) is intentional but may conflict if parent policy changes.
- Procedural macro build behavior can be sensitive to Rust/Meson version compatibility (Meson minimum is explicit, Rust toolchain minimum is not in this file).

### Study notes
- Confirm how `dep_pest_derive` is consumed in parent Meson files (likely via `dependency()`/`get_variable` from this subproject).
- Compare with other `*-2-rs/meson.build` packagefiles to verify consistent Rust option patterns and dependency exposure style.
- If debugging build issues, inspect whether `pest` and `pest_generator` subprojects export `lib` exactly as expected.

