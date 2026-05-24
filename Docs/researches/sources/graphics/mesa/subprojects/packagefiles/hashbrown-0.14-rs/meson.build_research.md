# Research: sources/graphics/mesa/subprojects/packagefiles/hashbrown-0.14-rs/meson.build

Source group: `group-021856-32bdbc1988a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/subprojects/packagefiles/hashbrown-0.14-rs/meson.build`

### Purpose
Defines a Meson build recipe for packaging the Rust `hashbrown` crate (`0.14.1`) as a native static library, then exposes it as a Meson dependency for reuse by other build targets.

### Important symbols and configuration
- `project('hashbrown', 'rust', ...)`
  - Declares Rust-only project metadata.
  - Pins:
    - `version: 0.14.1`
    - `license: MIT OR Apache-2.0`
    - `meson_version: >= 1.7.0`
- `rust_args = ['--cfg', 'feature="raw"']`
  - Forces compile-time cfg enabling crate feature `raw`.
- `lib = static_library('hashbrown', 'src/lib.rs', ...)`
  - Builds static Rust library from `src/lib.rs`.
  - `override_options` sets Rust edition to 2021 (`rust_std` + `build.rust_std`) and suppresses warnings (`warning_level=0`).
  - `rust_abi: 'rust'` keeps Rust ABI (not C ABI interop).
  - `native: true` builds for the build machine context.
- `dep_hashbrown = declare_dependency(link_with: [lib])`
  - Exports a reusable Meson dependency object for link consumers.

### Dependencies
- Direct toolchain/runtime dependency: Meson with Rust language support and Rust 2021-capable compiler.
- Source dependency: local crate source at `src/lib.rs`.
- No explicit external crate deps are declared in this file (may exist elsewhere in crate sources/Cargo metadata).

### Integration role
- Acts as a packagefile shim for Mesa’s subproject system, letting Mesa (or related subprojects) consume `hashbrown` as a Meson-managed static Rust library via `dep_hashbrown`.
- Encapsulates feature gating (`raw`) and edition policy centrally for consistent downstream linkage.

### Risks and caveats
- `native: true` can be problematic in cross-compilation scenarios if consumers expect target-machine artifacts.
- `warning_level=0` suppresses diagnostics, which may hide actionable issues during upgrades/toolchain changes.
- Hard-enabling `feature="raw"` may change API/internal behavior versus default crate feature sets; downstream assumptions must match.
- `rust_abi: 'rust'` prevents straightforward non-Rust ABI consumers without wrappers.

### Study notes
- Verify how/where `dep_hashbrown` is consumed in parent Meson files to confirm whether build-machine vs host-machine intent is correct.
- Compare with other Rust packagefiles in repo for consistent use of `native`, `rust_abi`, and warning policy.
- If investigating portability, prioritize cross-build paths and whether this library ever needs C ABI exposure.

