# Research: sources/virtualization-containers/qemu/rust/qemu-macros/meson.build

Source group: `group-036604-3d7caf19c104`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/rust/qemu-macros/Cargo.toml`

**Purpose**
- Defines the Rust crate metadata for `qemu_macros`, a **procedural macro** crate used by QEMU’s Rust bindings.

**Important symbols / configuration**
- `[package] name = "qemu_macros"`: crate identity.
- `publish = false`: internal crate, not intended for crates.io release.
- `resolver = "2"`: modern Cargo feature/dependency resolution behavior.
- Workspace-inherited fields (`edition`, `license`, `repository`, `rust-version`, etc.): centralizes policy/versioning in the workspace root.
- `[lib] proc-macro = true`: compiles as a proc-macro dylib, not a normal library.
- `[lints] workspace = true`: lint policy enforced from workspace-level config.

**Dependencies**
- `attrs = "0.2.9"`: likely helper for parsing/handling attributes.
- `proc-macro2`, `quote`, `syn` (`extra-traits` enabled): standard proc-macro stack for token parsing and generation.
- `syn` with `extra-traits` suggests debug/comparison friendliness for AST nodes (often useful in macro testing/dev).

**Integration role**
- Provides macro expansion utilities consumed by other Rust crates in the QEMU Rust tree.
- Uses workspace standards and version governance, indicating tight coupling with repo-wide Rust policy.

**Risks**
- Proc-macro crates are sensitive to `syn`/`proc-macro2` API evolution.
- Version drift between Cargo and Meson-managed Rust deps could cause build inconsistency.
- `publish = false` reduces external distribution risk but implies internal tooling/build assumptions.

**Study notes**
- Next useful file for deeper behavior understanding: `src/lib.rs` (macro entrypoints and exported derives/attributes).
- Compare workspace root `Cargo.toml`/lint config to see enforced edition/rust-version/lints.


### FILE: `sources/virtualization-containers/qemu/rust/qemu-macros/meson.build`

**Purpose**
- Meson-side build definition for the same `qemu_macros` proc-macro crate inside QEMU’s primary build system.

**Important symbols / configuration**
- `rust.proc_macro('qemu_macros', files('src/lib.rs'), dependencies: [...])`:
  - Builds proc-macro target from `src/lib.rs`.
  - Uses Meson-provided Rust deps (`*_rs_native`) rather than Cargo-only resolution.
- `qemu_macros = declare_dependency(link_with: _qemu_macros_rs)`:
  - Exposes the built macro artifact as a dependency object to other Meson targets.
- `rust.test('rust-qemu-macros-tests', _qemu_macros_rs, suite: ['unit', 'rust'])`:
  - Registers tests in unit/rust suites (at least smoke-level build/test integration).

**Dependencies**
- Meson targets: `attrs_rs_native`, `proc_macro2_rs_native`, `quote_rs_native`, `syn_rs_native`.
- Indicates native-toolchain Rust crate provisioning through Meson’s Rust integration.

**Integration role**
- Bridges Rust macro crate into QEMU’s Meson-first build graph.
- Enables other Rust components in QEMU to depend on this macro crate via Meson dependency plumbing.

**Risks**
- Dual build metadata (`Cargo.toml` + `meson.build`) can diverge (dependency versions/features/tests).
- Proc-macro build/link semantics may vary across toolchains/platforms; Meson-native crate mapping must stay aligned.
- Test target existence here does not reveal test source coverage depth.

**Study notes**
- Cross-check Meson definitions for `*_rs_native` in parent build files to confirm exact crate version pinning/features.
- Verify whether tests are macro-expansion tests or only compilation/link checks by locating associated Rust test sources.

