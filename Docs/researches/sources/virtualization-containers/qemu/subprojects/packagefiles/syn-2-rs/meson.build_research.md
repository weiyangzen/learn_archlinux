# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/syn-2-rs/meson.build

Source group: `group-036672-36ebe07d63e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/subprojects/packagefiles/syn-2-rs/meson.build`

**Purpose**
- Defines a Meson Rust subproject packaging `syn` (`version: 2.0.104`) as a static library for QEMU’s vendored/subproject build flow.
- Exposes `syn` to other Meson components via `meson.override_dependency('syn-2-rs', ...)`.

**Important symbols / configuration**
- `project('syn-2-rs', 'rust', meson_version: '>=1.5.0', license: 'MIT OR Apache-2.0')`
- Required Rust subprojects:
  - `proc-macro2-1-rs`
  - `quote-1-rs`
  - `unicode-ident-1-rs`
- Dependency handles (native-only): `proc_macro2_dep`, `quote_dep`, `unicode_ident_dep`
- Core build target: `_syn_rs = static_library('syn', files('src/lib.rs'), ...)`
  - `gnu_symbol_visibility: 'hidden'`
  - Rust edition forced via `override_options: ['rust_std=2021', 'build.rust_std=2021']`
  - `rust_abi: 'rust'`
  - `rust_args` enables many Syn features via `--cfg feature="..."`:
    - `full`, `derive`, `parsing`, `printing`, `clone-impls`, `proc-macro`, `extra-traits`
  - `--cap-lints allow` suppresses lint failures from dependency code
  - `native: true` indicates host-tool build context
- Export:
  - `syn_dep = declare_dependency(link_with: _syn_rs)`
  - `meson.override_dependency('syn-2-rs', syn_dep, native: true)`

**Dependencies**
- Direct Meson dependency resolution for three Rust crates (`proc-macro2`, `quote`, `unicode-ident`), all native/host side.

**Integration role**
- Acts as a packaging shim so Meson-based superprojects can depend on `syn-2-rs` without Cargo.
- Likely supports build-time Rust tooling/proc-macro ecosystem components in a controlled, vendored environment.

**Risks / caveats**
- Broad feature enablement (`full` + others) may increase compile time and binary size.
- `--cap-lints allow` can hide quality or compatibility warnings.
- `native: true` everywhere means this is not a target-runtime artifact; misuse in cross scenarios could cause confusion.
- Version pin (`2.0.104`) may drift from other Rust crate expectations if upstream deps change.

**Study notes**
- Confirm how top-level QEMU Meson pulls this override (search for `dependency('syn-2-rs', native: true)`).
- Compare enabled features against actual consumers to identify possible feature minimization.
- Check sibling packagefiles for consistent Rust crate pinning and native/host conventions.

