# Research: sources/graphics/mesa/subprojects/packagefiles/pest_generator-2-rs/meson.build

Source group: `group-021864-85b2426ba562`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/subprojects/packagefiles/pest_generator-2-rs/meson.build`

### Purpose
Defines a Meson build target for Rust crate `pest_generator` (version `2.8.0`) as a **native static library**, and exposes it as a Meson dependency for other subprojects/components.

### Important symbols / configuration
- `project(...)`:
  - Name: `pest_generator`
  - Language: `rust`
  - Version: `2.8.0`
  - License: `MIT OR Apache-2.0`
  - Requires Meson `>= 1.7.0`
- Subproject library handles:
  - `pest`, `pest_meta`, `quote`, `pm2` (`proc-macro2`), `syn`
- `rust_args`:
  - Enables cfg feature: `feature="std"`
- `static_library('pest_generator', 'src/lib.rs', ...)`:
  - Forces Rust edition via `override_options`: `rust_std=2021`, `build.rust_std=2021`
  - Suppresses warnings: `warning_level=0`
  - Links against parser/proc-macro ecosystem crates
  - `rust_abi : 'rust'`
  - `native : true` (host tool/library, not target runtime artifact)
- `dep_pest_generator = declare_dependency(...)`:
  - Re-exports linkage for `lib` plus selected transitive libs

### Dependencies
Direct Meson subproject dependencies:
- `pest-2-rs`
- `pest_meta-2-rs`
- `quote-1-rs`
- `proc-macro2-1-rs`
- `syn-2-rs`

### Integration role
Acts as packagefile glue in Mesa’s subproject packaging flow: builds vendored Rust crate(s) in a controlled way and provides `dep_pest_generator` for downstream Meson targets that need parser code-generation functionality.

### Risks / caveats
- `warning_level=0` may hide useful diagnostics during upgrades.
- `native : true` can be wrong if reused in cross/target contexts unintentionally.
- Dependency duplication between `link_with` in `static_library` and `declare_dependency` can complicate link behavior if altered inconsistently.
- Hardcoded `feature="std"` assumes std-enabled environment; unsuitable for `no_std` reuse.

### Study notes
- Check sibling packagefiles for consistent patterns of `native`, `rust_abi`, and transitive dependency export.
- Verify whether `dep_pest_generator` should include `pm2` explicitly (currently linked in `lib` but not listed in `declare_dependency`).
- If upgrading crate versions, review compatibility of `syn`/`quote`/`proc-macro2` triplet together.

