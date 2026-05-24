# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/proc-macro-error-attr-1-rs/meson.build

Source group: `group-036669-0931c9df042b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/subprojects/packagefiles/proc-macro-error-attr-1-rs/meson.build`

**Purpose**
- Defines a Meson Rust subproject for crate `proc-macro-error-attr` (version `1.12.0`) and exposes it as a Meson dependency `proc-macro-error-attr-1-rs`.
- Builds a Rust procedural macro target from `src/lib.rs`.

**Important symbols / configuration**
- `project(...)`: Rust project metadata, `meson_version >=1.5.0`, license `MIT OR Apache-2.0`.
- `subproject('proc-macro2-1-rs', required: true)` and `subproject('quote-1-rs', required: true)`: hard requirements.
- `dependency(..., native: true)`: proc-macro compile-time deps are resolved for the native/host toolchain.
- `rust.proc_macro('proc_macro_error_attr', ...)`:
  - `override_options: ['rust_std=2018', 'build.rust_std=2018']`
  - `rust_args: ['--cap-lints', 'allow']`
  - depends on `proc_macro2_dep`, `quote_dep`.
- `declare_dependency(link_with: _proc_macro_error_attr_rs)` + `meson.override_dependency(...)`: publishes and globally overrides lookup for this dependency name.

**Dependencies**
- Direct: `proc-macro2-1-rs`, `quote-1-rs`.
- Tooling: Meson Rust module (`import('rust')`) and Rust compiler support for proc macros.

**Integration role**
- Acts as a packaging shim so other Meson subprojects can request `dependency('proc-macro-error-attr-1-rs')` and receive this locally built proc-macro artifact.
- `override_dependency` ensures consumers use this packaged instance instead of external/system resolution.

**Risks**
- `--cap-lints allow` can hide warnings that might otherwise surface maintenance issues.
- `native: true` is correct for proc-macros but easy to misuse in cross builds if surrounding dependency wiring is inconsistent.
- Version pin (`1.12.0`) can drift from upstream crate ecosystem expectations.
- Global override may conflict if another part of the build expects a different variant/version.

**Study notes**
- In Meson, proc-macro crates are host tools; reviewing host-vs-target behavior is key for cross-compilation debugging.
- Verify downstream consumers rely on the exact overridden name `proc-macro-error-attr-1-rs`.
- Compare with sibling crate packagefiles in the same tree to confirm consistent Rust edition/lint policy.

