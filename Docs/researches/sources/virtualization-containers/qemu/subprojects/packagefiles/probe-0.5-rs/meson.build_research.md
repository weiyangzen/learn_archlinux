# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/probe-0.5-rs/meson.build

Source group: `group-036667-fea48b5ba8b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/subprojects/packagefiles/probe-0.5-rs/meson.build`

### Purpose
Defines a Meson-packaged Rust static library for `probe-0.5-rs` (version `0.5.2`) and exposes it as a Meson dependency override so parent builds (here, QEMU subproject packaging) can consume it uniformly.

### Important Symbols / Configuration
- `project('probe-0.5-rs', 'rust', ...)`
  - Requires Meson `>=1.5.0`
  - Declares dual license: `Apache-2.0 OR MIT`
- `_probe_rs = static_library('probe', files('src/lib.rs'), ...)`
  - Builds from `src/lib.rs`
  - `gnu_symbol_visibility: 'hidden'` reduces exported symbol surface
  - Forces Rust edition via `override_options`: `rust_std=2021` and `build.rust_std=2021`
  - `rust_abi: 'rust'` (Rust ABI, not C ABI)
  - `rust_args: ['--cap-lints', 'allow']` downgrades all lints to non-fatal
- `probe_deps = declare_dependency(link_with: _probe_rs)`
  - Creates consumable dependency object
- `meson.override_dependency('probe-0.5-rs', probe_deps)`
  - Rebinds dependency resolution for that name to this local build artifact

### Dependencies
- Build-time: Meson with Rust language support and a Rust toolchain supporting edition 2021.
- Source dependency: local `src/lib.rs`.
- No external library deps declared in this file.

### Integration Role
Acts as a vendored/packagefile shim in QEMU’s subproject flow: when build logic asks Meson for `dependency('probe-0.5-rs')`, it gets this statically built local library instead of an external/system package.

### Risks / Caveats
- `--cap-lints allow` can hide meaningful warnings, increasing long-term maintenance risk.
- `rust_abi: 'rust'` is not stable for cross-language ABI contracts; safe only if consumers are Rust-side or fully controlled.
- Forced edition (`2021`) may conflict with older toolchains in constrained environments.

### Study Notes
- This pattern (`static_library` + `declare_dependency` + `override_dependency`) is standard for Meson subproject vendoring.
- The presence of both `rust_std` and `build.rust_std` suggests defensive configuration for host/build context consistency in mixed or cross builds.

