# Research: sources/graphics/mesa/subprojects/packagefiles/syn-2-rs/meson.build

Source group: `group-021872-a48d73c6c370`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/subprojects/packagefiles/syn-2-rs/meson.build`

**Purpose**
- Meson build definition for vendored Rust crate `syn` (version `2.0.87`) as a static library within the repository’s Rust subproject packaging flow.

**Important symbols / configuration**
- `project('syn', 'rust', version: '2.0.87', ...)`: identifies crate metadata and requires Meson `>=1.7.0`.
- `rc = meson.get_compiler('rust')`: captures Rust compiler for version-gated config.
- `rust_args`: enables a broad feature set via `--cfg feature="..."`:
  - `default`, `derive`, `parsing`, `printing`, `clone-impls`, `proc-macro`, `quote`, `full`, `visit-mut`.
- Compiler compatibility cfg toggles:
  - `<1.36`: `syn_omit_await_from_token_macro`
  - `<1.39`: `syn_no_const_vec_new`
  - `<1.40`: `syn_no_non_exhaustive`
  - `<1.56`: `syn_no_negative_literal_parse`
- `static_library('syn', 'src/lib.rs', ...)`:
  - Forces Rust 2021 edition via `override_options` (`rust_std=2021`, `build.rust_std=2021`).
  - `warning_level=0` suppresses warnings for this vendored build.
  - `rust_abi: 'rust'`, `native: true`.

**Dependencies**
- Pulls sibling subprojects and links them directly:
  - `unicode-ident-1-rs` (`u_ind`)
  - `quote-1-rs` (`quote`)
  - `proc-macro2-1-rs` (`pm2`)
- Exports `dep_syn = declare_dependency(link_with : [lib, u_ind, quote, pm2])` for downstream Meson targets.

**Integration role**
- Acts as the Meson-packaged `syn` crate node in a local Rust dependency graph.
- `dep_syn` is the handoff object other subprojects use to consume `syn` plus its required linked crates.

**Risks**
- Feature surface is large (`full`, `visit-mut`, etc.), potentially increasing compile time and attack/maintenance surface.
- Version-gated compatibility cfgs depend on `syn` internals and old rustc behavior; could drift as toolchain policy changes.
- `warning_level=0` may hide useful diagnostics in vendor updates.
- Hard-pinning Rust 2021 may conflict with environments expecting different edition/toolchain constraints.

**Study notes**
- Verify where `dep_syn` is consumed to understand why this exact feature set is required.
- Check whether Mesa’s minimum Rust version still needs all legacy cfg shims.
- Compare with upstream crate feature defaults to detect over-enablement or stale compatibility flags.

