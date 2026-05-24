# Research: sources/virtualization-containers/qemu/rust/util/meson.build

Source group: `group-036614-eac748deb0aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/rust/util/Cargo.toml`

**Purpose**
- Defines the Rust crate `util` (`0.1.0`) as non-published internal bindings/wrapper code for `QEMU/util`.

**Important symbols/configuration**
- Crate identity: `name = "util"`, `description = "Rust bindings for QEMU/util"`, `resolver = "2"`, `publish = false`.
- Workspace-inherited package metadata: authors, edition, homepage, license, repository, rust-version.
- Workspace lint policy is enforced via `[lints] workspace = true`.

**Dependencies**
- Workspace crates/libs: `anyhow`, `foreign`, `glib-sys`, `libc`.
- Local path crates:
  - `common` (`../common`) for shared Rust-side QEMU helpers.
  - `util-sys` (`../bindings/util-sys`) for low-level FFI bindings.

**Integration role**
- This crate sits above `util-sys` as the higher-level Rust-facing layer; `src/lib.rs` exposes modules (`error`, `log`, `module`, `prelude`, `timer`) and re-exports `util_sys` as `bindings`.

**Risks**
- Heavy workspace coupling: metadata, versions, and lint behavior depend on root workspace configuration.
- FFI safety and ABI drift risks are concentrated in the `util-sys` + `glib-sys` boundary.
- Not publishable externally (`publish = false`), so reuse is intentionally repo-internal only.

**Study notes**
- Follow into `src/error.rs`, `src/log.rs`, `src/module.rs`, and `src/timer.rs` for behavioral semantics.
- Cross-check with `../bindings/util-sys` for exact C symbol coverage and generated enum mappings.

---

## `sources/virtualization-containers/qemu/rust/util/meson.build`

**Purpose**
- Integrates the Rust `util` crate into QEMU’s Meson build/test pipeline as a static Rust library with C-side linkage dependencies.

**Important symbols/configuration**
- `_util_rs = static_library('util', 'src/lib.rs', ...)` builds the Rust static artifact.
- `util_rs = declare_dependency(link_with: [_util_rs], dependencies: [qemuutil, qom])` exports a reusable Meson dependency target.
- Test wiring:
  - `rust.test('rust-util-tests', _util_rs, suite: ['unit', 'rust'])`
  - `rust.doctest('rust-util-rs-doctests', _util_rs, dependencies: util_rs, suite: ['doc', 'rust'])`
- Commented intent: doctests are treated like integration tests and require C object files; they run in build CI rather than lightweight check jobs.

**Dependencies**
- Rust-side Meson deps: `anyhow_rs`, `libc_rs`, `foreign_rs`, `glib_sys_rs`, `common_rs`, `util_sys_rs`.
- QEMU C-side deps: `qemuutil`, `qom`.

**Integration role**
- Bridge point between Rust crate compilation and the broader C/QOM QEMU link graph.
- Ensures both unit tests and doctests are executed with correct mixed-language linkage.

**Risks**
- Meson dependency drift: adding/removing Rust crate deps in `Cargo.toml` without matching Meson updates can break builds.
- Doctest environment sensitivity (needs C objects + link deps) can cause CI-only failures.
- Static library naming/link order issues may surface if other Meson targets define similarly named artifacts.

**Study notes**
- Validate alignment between Cargo dependencies and Meson dependency arrays whenever crate deps change.
- For failures, check whether they occur in `unit/rust` vs `doc/rust` suites; doctest failures may indicate missing C-link context rather than Rust logic bugs.

