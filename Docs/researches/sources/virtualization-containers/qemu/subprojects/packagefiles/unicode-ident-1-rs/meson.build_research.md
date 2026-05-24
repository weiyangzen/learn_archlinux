# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/unicode-ident-1-rs/meson.build

Source group: `group-036673-60510ce5c7d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/subprojects/packagefiles/unicode-ident-1-rs/meson.build`

**Purpose**
- Defines a Meson subproject that builds the Rust crate `unicode-ident` (version `1.0.12`) as a native static library and exposes it as an overridable dependency for QEMU’s build graph.

**Important symbols / configuration**
- `project('unicode-ident-1-rs', 'rust', ...)`
  - Declares Rust-only subproject.
  - Requires `meson >= 1.5.0`.
  - License metadata: `(MIT OR Apache-2.0) AND Unicode-DFS-2016`.
- `_unicode_ident_rs = static_library(...)`
  - Library name: `unicode_ident`.
  - Source: `src/lib.rs`.
  - `gnu_symbol_visibility: 'hidden'` minimizes exported symbols.
  - `override_options: ['rust_std=2021', 'build.rust_std=2021']` forces Rust 2021 edition for both host/build contexts.
  - `rust_abi: 'rust'` uses Rust ABI (not C ABI).
  - `rust_args: ['--cap-lints', 'allow']` downgrades lints to non-failing.
  - `native: true` builds for build machine (important in cross scenarios).
- `unicode_ident_dep = declare_dependency(link_with: _unicode_ident_rs)`
  - Wraps the static library into a Meson dependency object.
- `meson.override_dependency('unicode-ident-1-rs', unicode_ident_dep, native: true)`
  - Globally overrides dependency resolution so consumers asking for `unicode-ident-1-rs` get this vendored build.

**Dependencies**
- Explicit `dependencies: []` (no Meson-level external deps declared here).
- Implicitly depends on Rust toolchain and Meson Rust support.

**Integration role**
- Acts as a vendored/packagefile shim under QEMU `subprojects/packagefiles`, likely to satisfy Rust crate dependency resolution in a controlled/offline/reproducible way.
- `native: true` indicates this artifact is used during build-time tooling/procedural contexts rather than target runtime linkage.

**Risks / caveats**
- `--cap-lints allow` can hide warnings that might signal real issues during upgrades.
- `native: true` can be incorrect if a target-side Rust artifact is ever expected from this package.
- Rust ABI static lib is not C-linkable directly; only suitable for Rust-to-Rust integration unless wrapped elsewhere.
- Version pin (`1.0.12`) may drift from upstream security or compatibility updates.

**Study notes**
- Verify where `dependency('unicode-ident-1-rs', native: true)` is consumed to confirm host/build usage intent.
- Check neighboring packagefiles for consistent `native` and Rust edition policy.
- If build failures occur in cross builds, first inspect native-vs-target dependency requests and Meson machine context.

