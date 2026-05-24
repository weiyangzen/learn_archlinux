# Research: sources/virtualization-containers/qemu/rust/common/meson.build

Source group: `group-036590-7de9173f8cdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/rust/common/Cargo.toml`

**Purpose**
Defines the Rust crate metadata and dependency surface for QEMU’s `common` crate, which appears to host shared Rust-side utilities.

**Important symbols/configuration**
- `name = "common"`, `version = "0.1.0"`, `publish = false`: internal crate, not intended for crates.io publishing.
- `resolver = "2"`: enables modern Cargo feature resolution behavior.
- `*.workspace = true` fields (`authors`, `edition`, `license`, etc.): crate inherits canonical project-wide metadata and toolchain policy.
- `[lints] workspace = true`: lint policy is centrally enforced at workspace level.

**Dependencies**
- `libc.workspace = true`: relies on workspace-selected `libc` crate version/settings.
- `qemu_macros = { path = "../qemu-macros" }`: local procedural/declarative macro crate dependency.

**Integration role**
Acts as a workspace member wired to shared policy and local macro infrastructure; likely intended to provide reusable Rust components consumed by other QEMU Rust crates.

**Risks**
- Generic crate name (`common`) can be ambiguous in large workspaces.
- Workspace inheritance hides effective values; debugging version/edition/lint behavior requires checking root workspace config.
- Path dependency on `../qemu-macros` introduces local layout coupling.

**Study notes**
- Follow up in workspace root `Cargo.toml` for inherited metadata/lints/rust-version.
- Inspect `qemu-macros` crate API to understand compile-time code generation relied on here.

---

## FILE: `sources/virtualization-containers/qemu/rust/common/meson.build`

**Purpose**
Build-system bridge for compiling and testing the Rust `common` static library inside QEMU’s Meson-based build.

**Important symbols/configuration**
- `_common_cfg = run_command(rustc_args, '--config-headers', config_host_h, '--features', files('Cargo.toml'), ...)`
  - Generates Rust compiler arguments from QEMU config headers and Cargo feature metadata.
- `_common_rs = static_library('common', 'src/lib.rs', rust_args: _common_cfg, dependencies: [libc_rs, qemu_macros])`
  - Builds Rust static library target from `src/lib.rs`.
- `common_rs = declare_dependency(link_with: [_common_rs])`
  - Exposes linkable dependency object for other Meson targets.
- `rust.test('rust-common-tests', _common_rs, suite: ['unit', 'rust'])`
  - Registers unit tests.
- `rust.doctest(... suite: ['doc', 'rust'])`
  - Registers doctests in separate suite; comment clarifies C object dependency and CI placement (`build` jobs vs `check` jobs).

**Dependencies**
- Build-time: `rustc_args`, `config_host_h`, `Cargo.toml` feature info.
- Link/build deps: `libc_rs`, `qemu_macros`.
- Test-time: doctests depend on `common_rs` and implicitly on C object availability per comments.

**Integration role**
Connects Cargo-driven Rust configuration into Meson, and standardizes test/doctest execution in QEMU’s CI suite taxonomy.

**Risks**
- Config extraction via `run_command` is a critical path; failures there block compilation.
- Doctests requiring C object files create cross-language coupling and potential CI fragility if suite routing changes.
- Keeping Cargo feature declarations and Meson-derived rust args aligned is necessary to avoid mismatched builds.

**Study notes**
- Trace `rustc_args` helper definition to see exactly how headers/features map to `rustc` flags.
- Review CI job definitions for `unit/rust` vs `doc/rust` to understand expected coverage boundaries.

