# Research: sources/graphics/mesa/src/nouveau/rust/meson.build

Source group: `group-021701-24e003752d7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/nouveau/rust/meson.build`

### Purpose
Defines the Meson build wiring for a Rust static library (`bitview`) under Nouveau, including Rust/Clippy lint policy and an exported Meson dependency object for downstream linkage.

### Important symbols and configuration
- `nouveau_rust_args`:
  - Aggregates shared Rust flags via `rust_global_args` and `rust_2024_lint_args`.
  - Adds multiple `-A...` suppressions for Clippy/rustc lints:
    - Style/idiom suppressions (`identity_op`, `len_zero`, `manual_range_contains`, `redundant_field_names`, `upper_case_acronyms`, `write_with_newline`, `non_snake_case`).
    - Performance/readability tradeoff note on `needless_range_loop` (explicitly kept for local code-quality preference).
    - Domain-specific suppressions (`vec_box`, `not_unsafe_ptr_arg_deref` with note that nothing is public here).
- `_libbitview_rs = static_library(...)`:
  - Builds `bitview/lib.rs` as static library `bitview`.
  - `gnu_symbol_visibility : 'hidden'` reduces exported symbol surface.
  - `rust_abi : 'rust'` keeps Rust ABI (not C ABI).
  - Applies `rust_args : nouveau_rust_args`.
- `idep_bitview_rs = declare_dependency(link_with : _libbitview_rs)`:
  - Exposes the library as a Meson dependency for other build targets.

### Dependencies
- Internal build variables expected from outer Meson context:
  - `rust_global_args`
  - `rust_2024_lint_args`
- Source dependency:
  - `bitview/lib.rs`
- Meson Rust support (`static_library` with `rust_abi`/`rust_args`).

### Integration role
Acts as the Rust subcomponent entry in Nouveau’s Mesa build graph:
1. Defines Rust lint/compile policy.
2. Produces a linkable static artifact.
3. Publishes dependency handle (`idep_bitview_rs`) for consumers in sibling/parent Meson files.

### Risks / maintenance concerns
- Broad lint suppressions can hide real regressions and reduce signal from Clippy over time.
- `rust_abi : 'rust'` implies tight coupling to Rust toolchain expectations; unsuitable for stable external ABI boundaries.
- `gnu_symbol_visibility : 'hidden'` is good for encapsulation, but consumers must link through declared dependency paths correctly.
- Reliance on parent-scoped args means breakage if shared Rust arg variables are renamed/removed upstream.

### Study notes
- Track where `idep_bitview_rs` is consumed to understand call graph and feature ownership.
- Review `bitview/lib.rs` to see why specific Clippy suppressions are needed in practice.
- Compare with other Nouveau Rust Meson files to identify whether lint policy is centralized or drifting per-module.

