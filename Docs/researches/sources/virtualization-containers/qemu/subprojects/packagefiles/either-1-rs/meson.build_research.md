# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/either-1-rs/meson.build

Source group: `group-036662-255121992299`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/subprojects/packagefiles/either-1-rs/meson.build`

### Purpose
Build-system wrapper to vendor the Rust crate **`either`** (version `1.12.0`) as a Meson-managed static library for QEMU’s subproject/packagefiles flow, then expose it as a Meson dependency override.

### Important symbols / configuration
- `project('either-1-rs', 'rust', ...)`
  - Declares a Rust-only Meson project.
  - Pins metadata: `version: '1.12.0'`, `license: 'MIT OR Apache-2.0'`.
  - Requires Meson `>=1.5.0`.
- `_either_rs = static_library('either', files('src/lib.rs'), ...)`
  - Builds `src/lib.rs` into a static lib target named `either`.
  - `gnu_symbol_visibility: 'hidden'` reduces exported symbols on compatible toolchains.
  - `override_options: ['rust_std=2018', 'build.rust_std=2018']` forces Rust 2018 edition for target/build contexts.
  - `rust_abi: 'rust'` uses Rust ABI (not C ABI).
  - `rust_args`:
    - `--cap-lints allow` suppresses lint failures from dependency code.
    - `--cfg feature="use_std"` and `--cfg feature="use_alloc"` force-enable those crate cfg features.
  - `native: true` marks it as a build-machine (native) artifact.
- `either_dep = declare_dependency(link_with: _either_rs)`
  - Creates consumable dependency object.
- `meson.override_dependency('either-1-rs', either_dep, native: true)`
  - Any Meson lookup of `either-1-rs` resolves to this local packaged build.

### Dependencies
- No explicit Meson dependencies (`dependencies: []`), so this crate is treated as self-contained here.
- Implicit dependency on Rust toolchain and Meson Rust support.

### Integration role
Acts as a **vendored Rust crate adapter** in QEMU’s subprojects tree:
- Provides deterministic local build of `either` without system crate resolution.
- Makes downstream Meson targets consume `either-1-rs` via `dependency()` transparently through override.

### Risks / caveats
- `native: true` means host-only usage; could be wrong if target-side Rust artifact is needed in cross builds.
- Forced cfg features (`use_std`, `use_alloc`) may diverge from upstream/default feature selection expectations.
- `--cap-lints allow` can hide meaningful warnings in vendored code.
- Rust 2018 lock-in may conflict if surrounding code/tooling expects newer edition semantics.

### Study notes
- Check where `dependency('either-1-rs', native: true/false)` is consumed to confirm native-only intent.
- Compare with other Rust packagefiles in the tree for consistency in `rust_std`, feature cfg injection, and override naming conventions.
- If debugging cross builds, verify whether a non-native variant is also defined elsewhere.

