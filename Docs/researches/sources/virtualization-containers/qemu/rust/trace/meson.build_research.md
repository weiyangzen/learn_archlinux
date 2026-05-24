# Research: sources/virtualization-containers/qemu/rust/trace/meson.build

Source group: `group-036612-512febb44cd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/rust/trace/Cargo.toml`

### Purpose
Defines the Rust crate metadata and dependency surface for QEMU’s Rust-side tracing support crate (`name = "trace"`), marked as internal (`publish = false`).

### Important symbols / configuration
- `[package]`
  - `name = "trace"`, `version = "0.1.0"`, description indicates tracing infrastructure support.
  - `resolver = "2"` enables modern Cargo feature resolution behavior.
  - Workspace-inherited fields: `edition`, `homepage`, `license`, `repository`, `rust-version`.
- `[dependencies]`
  - `libc` from workspace: shared libc versioning/policy across QEMU Rust crates.
  - `probe = "0.5"`: explicit tracing/probe helper crate dependency.
- `[lints] workspace = true`
  - Centralized lint policy enforced from workspace root.

### Dependencies
- Direct: `libc`, `probe`.
- Implicit: workspace root must define shared package metadata and lint rules.

### Integration role
Acts as the Rust package contract for the trace static library built in Meson. Cargo-side configuration is aligned to workspace governance and likely consumed by Meson-generated Rust build targets.

### Risks
- `probe = "0.5"` is pinned by semver range; minor updates could alter behavior unless lockfile discipline is strict.
- Strong reliance on workspace settings means local standalone build of this crate may fail without workspace context.
- Internal crate (`publish = false`) reduces accidental distribution risk but may mask portability issues until integrated builds.

### Study notes
- Check workspace root `Cargo.toml` for exact lint and rust-version constraints.
- Verify why `probe` is external-versioned while `libc` is workspace-pinned.
- Confirm whether this crate is built only via Meson or also via direct Cargo workflows.

---

## `sources/virtualization-containers/qemu/rust/trace/meson.build`

### Purpose
Bridges Rust trace crate sources into QEMU’s Meson build graph, producing a static library and exported dependency object.

### Important symbols / configuration
- `rust = import('rust')`
  - Enables Meson Rust module usage in this sub-build.
- `configure_file(...) -> lib_rs`
  - Rewrites/copies `src/lib.rs` into build dir as `lib.rs`.
  - Injects `MESON_BUILD_ROOT` variable into configured source.
- `static_library('trace', lib_rs, trace_rs_targets, dependencies: [libc_rs, probe_rs])`
  - Builds static Rust library `trace`.
  - Includes generated Rust targets (`trace_rs_targets`) in addition to configured `lib.rs`.
  - Links against Meson-provided Rust deps `libc_rs` and `probe_rs`.
- `trace_rs = declare_dependency(link_with: _trace_rs)`
  - Exposes this library as a reusable Meson dependency for other components.

### Dependencies
- Build-time Meson variables/targets expected from outer scope:
  - `trace_rs_targets`, `libc_rs`, `probe_rs`.
- Rust toolchain integration via Meson Rust module.

### Integration role
This file is the build-system integration point: it turns Rust tracing code plus generated trace artifacts into a linkable static library consumable by other QEMU build units through `trace_rs`.

### Risks
- Hidden coupling to parent Meson context (undefined here): missing `trace_rs_targets`/`libc_rs`/`probe_rs` will break build.
- `configure_file` templating of `lib.rs` can introduce subtle source divergence between repo and build output.
- Static linking choice may affect binary size and duplicate code across final artifacts if reused broadly.

### Study notes
- Locate definitions of `trace_rs_targets`, `libc_rs`, and `probe_rs` in parent Meson files to understand generation flow.
- Inspect `src/lib.rs` for `@MESON_BUILD_ROOT@` substitutions and why build-root injection is required.
- Trace where `trace_rs` dependency is consumed to map end-to-end tracing pipeline.

