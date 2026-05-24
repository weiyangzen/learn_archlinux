# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/bilge-0.2-rs/meson.build

Source group: `group-036660-79a79c2d52b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/subprojects/packagefiles/bilge-0.2-rs/meson.build`

### Purpose
Defines a Meson Rust subproject packaging `bilge` version `0.2.0` as a static library, then exposes it to the parent build via Meson dependency override (`bilge-0.2-rs`).

### Important symbols / configuration
- `project('bilge-0.2-rs', 'rust', ...)`
  - Declares language (`rust`), Meson minimum (`>=1.5.0`), version, and dual license string.
- `subproject('arbitrary-int-1-rs', required: true)`
- `subproject('bilge-impl-0.2-rs', required: true)`
  - Hard-requires two Rust subprojects before build can proceed.
- `arbitrary_int_dep = dependency('arbitrary-int-1-rs')`
- `bilge_impl_dep = dependency('bilge-impl-0.2-rs')`
  - Pulls Meson dependency objects exported by those subprojects.
- `static_library('bilge', 'src/lib.rs', ...)`
  - Builds Rust static lib from `src/lib.rs`.
  - Forces Rust edition 2021 (`override_options`: `rust_std=2021`, `build.rust_std=2021`).
  - `rust_abi: 'rust'` (Rust ABI, not C ABI).
  - `rust_args: ['--cap-lints', 'allow']` caps all lints to allow level.
  - Links declared Rust deps.
- `declare_dependency(link_with: [lib])`
  - Wraps produced static library as consumable dependency.
- `meson.override_dependency('bilge-0.2-rs', bilge_dep)`
  - Registers canonical dependency name override for parent/subprojects.

### Dependencies
- Internal Meson subprojects:
  - `arbitrary-int-1-rs`
  - `bilge-impl-0.2-rs`
- Build system/runtime requirements:
  - Meson `>=1.5.0`
  - Rust toolchain compatible with edition 2021

### Integration role
Acts as a vendored packagefile bridge so QEMU’s Meson superproject can resolve `dependency('bilge-0.2-rs')` to this local static Rust build rather than external system crates/pkg-config.

### Risks
- `--cap-lints allow` can hide warnings that would otherwise surface quality or compatibility issues.
- `required: true` on both subprojects makes build brittle if packaging layout or subproject naming changes.
- `rust_abi: 'rust'` limits direct non-Rust ABI interoperability expectations.
- Edition pinning to 2021 may conflict with older toolchains.

### Study notes
- Verify how parent QEMU Meson files request `bilge-0.2-rs` (override consumption path).
- Check corresponding packagefiles for `arbitrary-int-1-rs` and `bilge-impl-0.2-rs` to understand transitive compile options and proc-macro behavior.
- Confirm whether lint suppression here is intentional policy across Rust subprojects or a local workaround.

