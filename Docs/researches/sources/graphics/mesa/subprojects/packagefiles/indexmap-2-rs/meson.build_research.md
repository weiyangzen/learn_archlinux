# Research: sources/graphics/mesa/subprojects/packagefiles/indexmap-2-rs/meson.build

Source group: `group-021857-03af2e06baf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/subprojects/packagefiles/indexmap-2-rs/meson.build`

### Purpose
Meson build definition for vendored Rust crate `indexmap` (version `2.2.6`) inside Mesa’s subproject packaging tree. It compiles `indexmap` as a native static Rust library and exposes it as a Meson dependency object for other subprojects/components.

### Important symbols and configuration
- `project(...)`:
  - Name: `indexmap`
  - Language: `rust`
  - Version/license metadata: `2.2.6`, `MIT OR Apache-2.0`
  - Requires Meson `>= 1.7.0`
- `dep_equivalent`, `dep_hashbrown`:
  - Pulled from sibling Rust subprojects:
    - `equivalent-1-rs`
    - `hashbrown-0.14-rs`
- `rust_args`:
  - Enables crate feature via cfg: `feature="std"`
- `lib = static_library(...)`:
  - Source: `src/lib.rs`
  - Rust edition forced via `override_options`: `rust_std=2021` (and `build.rust_std=2021`)
  - `warning_level=0` suppresses warnings
  - `rust_abi : 'rust'`
  - `native : true` (builds for build machine, not target machine)
  - Links dependency crates (`dep_equivalent`, `dep_hashbrown`)
- `dep_indexmap = declare_dependency(link_with : [lib])`:
  - Exposes built static lib to dependents in Meson graph.

### Dependencies
- Direct Meson subproject deps:
  - `equivalent-1-rs` (`dep_equivalent`)
  - `hashbrown-0.14-rs` (`dep_hashbrown`)
- Toolchain/runtime assumptions:
  - Rust toolchain supporting edition 2021
  - Meson Rust module behavior compatible with static crate packaging

### Integration role
Acts as a packaging bridge from Rust crate source to Mesa’s Meson dependency model. Other packagefiles/subprojects can consume `dep_indexmap` without handling Cargo directly, keeping Rust crate resolution pinned and deterministic within Mesa’s vendored subproject ecosystem.

### Risks / caveats
- `native : true` can be problematic in cross-compilation contexts if consumers expect target-arch artifacts.
- `warning_level=0` may hide useful diagnostics during upgrades or patching.
- Hard-pinned dependency subproject names/versions (`hashbrown-0.14-rs`, etc.) increase maintenance friction during version bumps.
- Feature set is minimal (`std` only via cfg); missing expected optional features could surface as compile/link mismatches in downstream users.

### Study notes
- Confirm whether Mesa consumers need host-tools-only behavior (`native:true`) or target linkage.
- Compare with other Rust crate packagefiles in this repo for consistent edition/ABI/feature conventions.
- On upgrade, validate:
  - required feature flags,
  - dependency subproject version alignment,
  - whether `declare_dependency` should also expose include/compile args (if future Rust/C interop appears).

