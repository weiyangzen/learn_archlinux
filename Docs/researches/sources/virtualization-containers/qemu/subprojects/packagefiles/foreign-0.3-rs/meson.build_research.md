# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/foreign-0.3-rs/meson.build

Source group: `group-036663-ad23aa332128`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/subprojects/packagefiles/foreign-0.3-rs/meson.build`

### Purpose
Defines a Meson subproject that builds a Rust static library for `foreign-0.3-rs` and exposes it as a Meson dependency override (`foreign-0.3-rs`) for other QEMU subprojects/components.

### Important symbols / configuration
- `project('foreign-0.3-rs', 'rust', ...)`
  - Declares Rust-language project metadata.
  - `meson_version: '>=1.5.0'` enforces newer Meson features.
  - Project `version: '0.2.0'` (packaging/build version; not necessarily matching crate naming).
  - License is dual `MIT OR Apache-2.0`.
- `subproject('libc-0.2-rs', required: true)` + `dependency('libc-0.2-rs')`
  - Hard requirement on vendored Rust `libc` package.
- `static_library('foreign', files('src/lib.rs'), ...)`
  - Builds static Rust artifact from `src/lib.rs`.
  - `gnu_symbol_visibility: 'hidden'` minimizes exported symbols.
  - `override_options: ['rust_std=2021', 'build.rust_std=2021']` pins Rust edition/toolchain behavior to 2021.
  - `rust_abi: 'rust'` uses Rust ABI (not C ABI).
  - `rust_args: ['--cap-lints', 'allow']` suppresses lint failures from breaking build.
  - `dependencies: [libc_rs]`.
- `declare_dependency(link_with: _foreign_rs)` + `meson.override_dependency('foreign-0.3-rs', foreign_dep)`
  - Publishes a canonical dependency object so consumers resolving `foreign-0.3-rs` get this local build product.

### Dependencies
- Direct:
  - Meson >= 1.5.0
  - Rust toolchain with 2021 edition support
  - Subproject/dependency `libc-0.2-rs`
- Build linkage:
  - Static linking to the produced `foreign` library via `foreign_dep`.

### Integration role
Acts as a vendored Rust crate bridge inside QEMU’s Meson dependency graph:
- Normalizes how downstream targets obtain `foreign-0.3-rs`.
- Ensures local/subproject resolution instead of system/global crate resolution.
- Supports reproducible builds by pinning dependency and Rust std settings.

### Risks / caveats
- `--cap-lints allow` can hide useful warnings and potential future breakages.
- Rust ABI choice (`rust_abi: 'rust'`) means this target is for Rust-to-Rust linkage paths, not stable C ABI exposure.
- Version naming mismatch potential (`foreign-0.3-rs` project name vs `version: 0.2.0`) can confuse maintenance unless intentionally aligned with packaging conventions.
- Hard dependency on vendored `libc-0.2-rs` can block build if subproject layout changes.

### Study notes
- Check sibling packagefiles for the same pattern (`declare_dependency` + `override_dependency`) to understand repo-wide Rust vendoring strategy.
- Verify whether any consumer expects C ABI exports; if so, this build definition would need explicit `cdylib`/FFI handling elsewhere.
- Track why lint capping is enabled (third-party code noise vs compatibility workaround).

