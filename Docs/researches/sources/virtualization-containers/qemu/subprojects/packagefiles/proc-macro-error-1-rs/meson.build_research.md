# Research: sources/virtualization-containers/qemu/subprojects/packagefiles/proc-macro-error-1-rs/meson.build

Source group: `group-036668-82b861ffa693`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/subprojects/packagefiles/proc-macro-error-1-rs/meson.build`

### Purpose
Defines a Meson Rust subproject for `proc-macro-error-1-rs` (version `1.0.4`) and exports it as an overrideable Meson dependency (`proc-macro-error-1-rs`) for native build use.

### Important symbols / configuration
- `project('proc-macro-error-1-rs', 'rust', ...)`
  - Sets crate metadata, license, and Meson minimum version (`>=1.5.0`).
- Required subprojects:
  - `proc-macro-error-attr-1-rs`
  - `quote-1-rs`
  - `syn-2-rs`
  - `proc-macro2-1-rs`
- Dependency handles (all `native: true`):
  - `proc_macro_error_attr_dep`, `proc_macro2_dep`, `quote_dep`, `syn_dep`
- Rust library target:
  - `_proc_macro_error_rs = static_library('proc_macro_error', files('src/lib.rs'), ...)`
  - Forces Rust 2018 edition via `override_options`.
  - `rust_args` include:
    - `--cap-lints allow` (downgrade lint strictness),
    - `--cfg use_fallback`,
    - `--cfg feature="syn-error"`,
    - `-A non_fmt_panics`.
- Export/registration:
  - `proc_macro_error_dep = declare_dependency(link_with: _proc_macro_error_rs)`
  - `meson.override_dependency('proc-macro-error-1-rs', proc_macro_error_dep, native: true)`

### Dependencies
Directly depends on four Rust crate subprojects (`proc-macro-error-attr`, `proc-macro2`, `quote`, `syn`) resolved as Meson dependencies for native compilation.

### Integration role
Acts as Meson packaging glue so other subprojects can request `dependency('proc-macro-error-1-rs', native: true)` and receive this locally built static Rust library, rather than resolving externally.

### Risks / maintenance concerns
- `--cap-lints allow` and `-A non_fmt_panics` can hide actionable warnings.
- Hardcoded Rust edition (`2018`) may constrain forward migration.
- Feature/config forcing (`use_fallback`, `syn-error`) may diverge from upstream/default Cargo feature behavior.
- `native: true` everywhere implies host-tool usage; cross-compilation scenarios need careful validation.

### Study notes
- This file is infrastructure-level (build wiring), not crate logic.
- Key research path for behavior is `src/lib.rs` plus how consuming Meson targets request `proc-macro-error-1-rs`.
- Compare with sibling packagefiles for other Rust crates to confirm consistent vendoring/override pattern.

