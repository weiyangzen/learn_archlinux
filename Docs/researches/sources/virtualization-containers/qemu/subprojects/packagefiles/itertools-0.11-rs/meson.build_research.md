# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/itertools-0.11-rs/meson.build

Source group: `group-036665-40b7a93a34ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/subprojects/packagefiles/itertools-0.11-rs/meson.build`

### Purpose
Meson build definition for vendoring/building the Rust crate `itertools` version `0.11.0` as a native static library inside QEMU’s subproject/packagefiles flow, then exposing it as a Meson dependency override.

### Important symbols / configuration
- `project('itertools-0.11-rs', 'rust', ...)`
  - Declares Rust project metadata (`version`, `license`, `meson_version >=1.5.0`).
- `subproject('either-1-rs', required: true)`
  - Hard requirement on the `either` Rust subproject.
- `either_dep = dependency('either-1-rs', native: true)`
  - Resolves native dependency handle.
- `_itertools_rs = static_library('itertools', files('src/lib.rs'), ...)`
  - Builds `src/lib.rs` into a static Rust library.
  - `gnu_symbol_visibility: 'hidden'` reduces exported symbols.
  - `override_options: ['rust_std=2018', 'build.rust_std=2018']` pins Rust edition/std setting at build and host scopes.
  - `rust_abi: 'rust'` uses Rust ABI.
  - `rust_args` sets:
    - `--cap-lints allow` (suppresses lint failures),
    - `--cfg feature="use_std"`,
    - `--cfg feature="use_alloc"`.
  - `native: true` indicates build for native machine context.
- `itertools_dep = declare_dependency(link_with: _itertools_rs)`
  - Creates consumable Meson dependency object.
- `meson.override_dependency('itertools-0.11-rs', itertools_dep, native: true)`
  - Forces users requesting this dependency name to receive this local build.

### Dependencies
- Direct: `either-1-rs` (required).
- Build system/tooling: Meson Rust support and a Rust toolchain capable of the configured std/edition.

### Integration role
Acts as a packagefile shim that maps a Rust crate into Meson’s dependency graph for QEMU subprojects. The override mechanism ensures consistent, in-tree resolution instead of external/system crate resolution.

### Risks / caveats
- `--cap-lints allow` may hide quality/regression signals during build.
- Forced feature cfg (`use_std`, `use_alloc`) can diverge from upstream/default feature expectations.
- `native: true` scoping must match consumers; misuse across host/target contexts could cause resolution/build mismatches.
- Tight coupling to `either-1-rs` subproject availability/version.

### Study notes
- Compare with other Rust packagefiles in the tree to understand the project’s standard vendoring pattern.
- Trace where `dependency('itertools-0.11-rs')` is consumed to verify native/host expectations.
- Check whether edition pinning (`2018`) is policy-wide or crate-specific.

