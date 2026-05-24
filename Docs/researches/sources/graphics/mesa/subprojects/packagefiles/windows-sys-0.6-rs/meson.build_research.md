# Research: sources/graphics/mesa/subprojects/packagefiles/windows-sys-0.6-rs/meson.build

Source group: `group-021878-b1d9231fa3f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/subprojects/packagefiles/windows-sys-0.6-rs/meson.build`

### Purpose
This Meson file packages the Rust crate `windows-sys` (version `0.61.1`) as a static library for Mesa’s vendored/subproject build flow, with selected Windows API feature gates enabled via Rust `--cfg` flags.

### Important symbols and configuration
- `project('windows-sys', 'rust', version: '0.61.1', ...)`
- `windows_link = subproject('windows-link-0.2-rs').get_variable('lib')`
- `windows_sys_args`: explicit feature-style cfg flags:
  - `Win32`
  - `Win32_Networking`
  - `Win32_Networking_WinSock`
  - `Win32_Foundation`
  - `Win32_Foundation_WinSock`
  - `Win32_System`
  - `Win32_System_Diagnostics`
  - `Win32_System_Diagnostics_Debug`
- `lib = static_library('windows_sys', 'src/lib.rs', ...)`
  - Forces Rust 2021 (`rust_std=2021`, `build.rust_std=2021`)
  - `warning_level=0`
  - `link_with: [windows_link]`
  - `rust_abi: 'rust'`
  - `rust_args: windows_sys_args`
- `dep_windows_sys = declare_dependency(link_with: [lib])` exposes link dependency to parent build logic.

### Dependencies
- Direct Meson subproject dependency: `windows-link-0.2-rs` (`lib` variable consumed).
- Rust source entrypoint: `src/lib.rs`.
- Requires Meson `>= 1.7.0`.

### Integration role
Acts as a packaging/adaptation layer so Mesa’s Meson build can consume `windows-sys` as an internal static Rust component with deterministic API surface (through hardcoded cfg feature selection), then re-export it as `dep_windows_sys` for downstream subprojects/targets.

### Risks
- Feature gating is hardcoded; missing APIs later needed by callers will require updating `windows_sys_args`.
- Using raw `--cfg feature="..."` instead of Cargo feature resolution can drift from upstream crate expectations.
- `warning_level=0` may hide useful diagnostics.
- Tight coupling to subproject name/version (`windows-link-0.2-rs`) can break if packagefile naming changes.

### Study notes
- Compare enabled cfg set with actual Windows APIs used in Mesa Rust-side code to validate minimal vs sufficient surface.
- Trace where `dep_windows_sys` is consumed to understand transitive Windows platform requirements.
- Check adjacent packagefiles for similar Rust-crate-to-Meson patterns; this is likely a repeated vendoring template.

