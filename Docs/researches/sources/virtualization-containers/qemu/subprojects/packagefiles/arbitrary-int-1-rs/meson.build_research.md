# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/arbitrary-int-1-rs/meson.build

Source group: `group-036656-ab52c3a675e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/subprojects/packagefiles/arbitrary-int-1-rs/meson.build`

### Purpose
Defines a Meson subproject wrapper for the Rust crate `arbitrary-int` (version `1.2.7`) as a static library, then exposes it as an overridable Meson dependency for QEMU’s build graph.

### Important symbols / configuration
- `project('arbitrary-int-1-rs', 'rust', ...)`
  - Rust-only subproject.
  - Requires `meson >=1.5.0`.
  - Metadata: version `1.2.7`, license `MIT`.
- `_arbitrary_int_rs = static_library(...)`
  - Builds `src/lib.rs` into static lib target name `arbitrary_int`.
  - `gnu_symbol_visibility: 'hidden'` limits exported symbols (link hygiene).
  - `override_options: ['rust_std=2021', 'build.rust_std=2021']` forces Rust 2021 edition for target/build context.
  - `rust_args: ['--cap-lints', 'allow']` downgrades all lints to non-fatal.
  - `rust_abi: 'rust'` uses Rust ABI.
  - `dependencies: []` explicit no extra Meson deps here.
- `arbitrary_int_dep = declare_dependency(link_with: _arbitrary_int_rs)`
  - Wraps static lib as consumable dependency object.
- `meson.override_dependency('arbitrary-int-1-rs', arbitrary_int_dep)`
  - Registers canonical dependency name so parent/sibling build files can resolve this subproject-provided dep transparently.

### Dependencies
- Internal source dependency only: `src/lib.rs`.
- No declared external Meson dependencies in this file.
- Depends on Meson Rust support and Rust toolchain capable of 2021 edition.

### Integration role
Acts as a packagefile shim in QEMU’s `subprojects/packagefiles` flow: it normalizes a Rust crate into Meson dependency form and overrides dependency resolution under the name `arbitrary-int-1-rs`, enabling consistent linkage from higher-level QEMU build definitions.

### Risks / caveats
- `--cap-lints allow` can hide important warnings in vendored code.
- `rust_abi: 'rust'` is not C ABI; safe only if consumed from Rust-side linkage expectations.
- Hard pin to Rust 2021 may conflict if top-level toolchain constraints diverge.
- Static linking can increase binary size and duplicate code across multiple static consumers.

### Study notes
- This file is build-plumbing, not crate logic; behavior of integer functionality lives in `src/lib.rs`.
- Key research follow-up is where `dependency('arbitrary-int-1-rs')` is requested in QEMU Meson files to map actual usage paths.

