# Research: sources/virtualization-containers/qemu/rust/bql/meson.build

Source group: `group-036586-1adf6e277212`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/rust/bql/Cargo.toml`

**Purpose**
- Defines the Rust crate `bql` (`0.1.0`) for QEMU/BQL bindings.
- Internal crate (`publish = false`) with workspace-governed metadata and policy.

**Important symbols/config**
- `resolver = "2"`: modern feature resolver behavior.
- Workspace-inherited fields (`authors`, `edition`, `license`, `rust-version`, etc.) centralize project policy.
- Features:
  - `default = ["debug_cell"]`
  - `debug_cell = []` (flag-style feature)
- `lints.workspace = true`: lint policy controlled at workspace level.

**Dependencies**
- `glib-sys.workspace = true` (workspace-provided FFI binding dependency).
- `util-sys = { path = "../bindings/util-sys" }` (local path dependency).

**Integration role**
- Acts as a Rust-side binding layer in QEMU’s Rust tree, likely consuming C-side utilities via `*-sys` crates.

**Risks**
- Feature behavior is split between Cargo metadata and Meson-driven build; drift is possible if Meson feature injection diverges from Cargo defaults.
- Workspace inheritance obscures effective values unless workspace root is inspected.

**Study notes**
- Check workspace root `Cargo.toml` for actual inherited metadata/lint/rust-version.
- Inspect `util-sys` API surface to understand low-level boundary assumptions.


## `sources/virtualization-containers/qemu/rust/bql/meson.build`

**Purpose**
- Builds the `bql` Rust static library via Meson and wires it into QEMU’s dependency graph.
- Defines doctest execution strategy for CI.

**Important symbols/config**
- `_bql_cfg`: generated from `run_command(rustc_args, '--config-headers', config_host_h, '--features', files('Cargo.toml'), ...)`.
- Conditional feature injection:
  - if `get_option('debug_mutex')` then append `--cfg feature="debug_cell"`.
- `_bql_rs = static_library('bql', 'src/lib.rs', rust_args: _bql_cfg, dependencies: [glib_sys_rs, util_sys_rs])`.
- `bql_rs = declare_dependency(link_with: [_bql_rs], dependencies: [qemuutil])`.
- `rust.doctest(...)` in suites `['doc', 'rust']`; comments clarify doctests require C object files and run in build CI, not lightweight check CI.

**Dependencies**
- Rust deps at Meson level: `glib_sys_rs`, `util_sys_rs`.
- Exported dependency adds `qemuutil` for consumers.
- Build-time helper/tooling dependency on `rustc_args` and `config_host_h`.

**Integration role**
- Bridge between Rust crate configuration and QEMU’s Meson/C build system.
- Ensures downstream targets can link `bql` plus required QEMU utility components.

**Risks**
- Potential feature mismatch between Cargo defaults and Meson-added cfg flags (especially around `debug_cell`/`debug_mutex` semantics).
- Doctest coupling to C objects can cause CI variability if build artifacts/suite routing changes.
- Tight dependence on helper-generated rust args: failures there can silently alter compile configuration.

**Study notes**
- Inspect where `debug_mutex` is defined to confirm intended mapping to `debug_cell`.
- Trace `rustc_args` implementation to verify how Cargo features/defaults are translated.
- Review `src/lib.rs` doctests to identify C-link/runtime assumptions.

