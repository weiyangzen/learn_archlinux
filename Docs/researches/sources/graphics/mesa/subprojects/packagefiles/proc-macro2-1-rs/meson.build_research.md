# Research: sources/graphics/mesa/subprojects/packagefiles/proc-macro2-1-rs/meson.build

Source group: `group-021866-46f5df749a77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/subprojects/packagefiles/proc-macro2-1-rs/meson.build`

### Purpose
Meson build definition for vendoring/building Rust crate `proc-macro2` (`v1.0.86`) as a **native static library** inside Mesa’s subproject packaging flow. It enforces Rust toolchain minimums and maps compiler-version compatibility to crate cfg flags.

### Important Symbols / Configuration
- `project('proc-macro2', 'rust', version: '1.0.86', license: 'MIT OR Apache-2.0', meson_version: '>= 1.7.0')`
  - Declares crate metadata and Meson baseline.
- `rc = meson.get_compiler('rust')`
  - Captures rustc for version gating.
- `if rc.version().version_compare('< 1.31') error(...)`
  - Hard minimum rustc check.
- `rust_args = [...]`
  - Enables crate features/config:
  - `feature="proc-macro"`, `feature="default"`, `use_proc_macro`, `wrap_proc_macro`.
- Version-conditional cfg additions (`no_*` flags) for `<1.32`, `<1.39`, `<1.44`, `<1.45`, `<1.47`, `<1.54`, `<1.55`, `<1.57`, `<1.66`, `<1.79`) to preserve compatibility with older rustc behavior.
- `override_options : ['rust_std=2021', 'build.rust_std=2021', 'warning_level=0']`
  - Forces Rust 2021 edition and suppresses warning noise.
- `rust_abi : 'rust'`, `native : true`
  - Built for build-machine/tooling usage, not target runtime ABI interop.

### Dependencies
- `u_ind = subproject('unicode-ident-1-rs').get_variable('lib')`
- `link_with : u_ind`
  - Explicit static link dependency on vendored `unicode-ident` crate library.

### Integration Role
Acts as a packagefile override/wrapper for a Rust dependency within Mesa’s Meson subproject ecosystem, ensuring deterministic in-tree build behavior without relying on Cargo resolution at this layer.

### Risks
- Rust-version/cfg matrix can drift from upstream crate expectations; missing/obsolete `no_*` flags may break older/newer toolchains.
- `warning_level=0` may hide useful diagnostics during maintenance.
- `native : true` can be incorrect if downstream expects target-built artifact in cross-build scenarios.

### Study Notes
- Compare these cfg gates against upstream `proc-macro2` release notes when bumping crate version.
- Confirm why `native : true` is required in this repo’s Rust dependency path (build-time tool vs target artifact).
- Check consistency with other `*-rs` packagefiles to avoid incompatible edition/toolchain assumptions.

