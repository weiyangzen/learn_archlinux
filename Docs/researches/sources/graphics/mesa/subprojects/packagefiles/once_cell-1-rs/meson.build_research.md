# Research: sources/graphics/mesa/subprojects/packagefiles/once_cell-1-rs/meson.build

Source group: `group-021860-1049537830cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/subprojects/packagefiles/once_cell-1-rs/meson.build`

**Purpose**
- Defines a Meson Rust subproject for `once_cell` (version `1.8.0`) and exposes it as a linkable dependency (`dep_once_cell`).

**Important symbols / configuration**
- `project(...)`:
  - Name: `once_cell`
  - Language: `rust`
  - Version: `1.8.0`
  - License: `MIT OR Apache-2.0`
  - Requires Meson `>= 1.7.0`
- `rust_args`:
  - Enables crate feature flag: `feature="std"`.
- `lib = static_library(...)`:
  - Builds from `src/lib.rs`.
  - Rust edition forced via `override_options`: `rust_std=2018`, `build.rust_std=2018`.
  - `warning_level=0` suppresses warnings at Meson warning level handling.
  - `rust_abi : 'rust'`.
  - `native : true` (host/native build machine target in Meson terms).
- `dep_once_cell = declare_dependency(link_with : [lib])`:
  - Exposes the built static library to downstream Meson targets.

**Dependencies**
- Direct source dependency: `src/lib.rs`.
- Tooling/runtime assumptions:
  - Rust toolchain compatible with edition 2018.
  - Meson Rust support (and Meson >= 1.7.0).

**Integration role**
- Acts as a packagefile/subproject shim so other Meson targets can depend on `once_cell` through `dep_once_cell` instead of external Cargo resolution.
- `native : true` suggests intended use by native/host-built Rust components (exact consumers not shown in this snippet).

**Risks / caveats**
- Feature set is fixed to `std`; no `no_std` variant here.
- Pinned crate version (`1.8.0`) may lag upstream fixes/features.
- `warning_level=0` can hide useful diagnostics during maintenance.
- `native : true` can be wrong for cross-target use if consumers actually need target-built artifacts.

**Study notes**
- `rust_std` and `build.rust_std` both being set indicates explicit control of Rust edition for both normal and build-context compilation.
- This file is purely build wiring; API behavior of `once_cell` itself is not visible here.

