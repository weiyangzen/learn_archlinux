# Research: sources/graphics/mesa/subprojects/packagefiles/pest-2-rs/meson.build

Source group: `group-021862-5cbed773986e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/subprojects/packagefiles/pest-2-rs/meson.build`

### Purpose
Defines a Meson-built Rust static library package for `pest` (version `2.8.0`) and exposes it as a Meson dependency object for other parts of the Mesa build graph.

### Important symbols / configuration
- `project('pest', 'rust', version : '2.8.0', ...)`
  - Declares a Rust-language Meson project with dual license metadata and minimum Meson `>= 1.7.0`.
- `ucd = subproject('ucd-trie-0.1-rs').get_variable('lib')`
  - Pulls the `lib` artifact from the `ucd-trie` Rust subproject.
- `lib = static_library('pest', 'src/lib.rs', ...)`
  - Builds `pest` as a **static** Rust library.
  - Key options:
    - `rust_std=2021` and `build.rust_std=2021`: enforces Rust 2021 edition for target/build contexts.
    - `warning_level=0`: suppresses warnings in this packaged subproject.
    - `rust_abi : 'rust'`: keeps Rust ABI (not C ABI).
    - `native : true`: build for the build machine context.
  - `link_with : [ucd]`: explicitly links with Unicode trie support.
- `dep_pest = declare_dependency(link_with : [lib, ucd])`
  - Exports a reusable Meson dependency containing both `pest` and its `ucd` dependency.

### Dependencies
- Direct Meson subproject dependency: `ucd-trie-0.1-rs` (`lib` variable).
- Toolchain/runtime assumptions:
  - Rust compiler supporting edition 2021.
  - Meson Rust integration with static library support.

### Integration role
Acts as a vendored/packagefile wrapper so upstream Mesa/subprojects can consume `pest` via `dep_pest` without Cargo, preserving Meson-native dependency wiring and deterministic subproject builds.

### Risks / constraints
- `warning_level=0` can hide actionable warnings during upgrades.
- `native : true` may be incorrect for cross/target builds if `pest` is expected on target side.
- Tight coupling to `ucd-trie-0.1-rs` variable name (`lib`) and availability; subproject API drift will break resolution.
- Static linking plus Rust ABI can complicate mixed-language linking/debugging if consumers expect C ABI artifacts.

### Study notes
- Check where `dep_pest` is consumed to confirm whether `native : true` is intentional.
- Verify if `pest` crate version in this packagefile must track parser grammar features used elsewhere.
- Compare with adjacent `*-rs` packagefiles for consistent `rust_std`, ABI, and warning policy patterns.

