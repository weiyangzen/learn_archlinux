# Research: sources/graphics/mesa/subprojects/packagefiles/quote-1-rs/meson.build

Source group: `group-021867-cabaeaf1ee5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/subprojects/packagefiles/quote-1-rs/meson.build`

**Purpose**
- Meson build recipe for vendored Rust crate `quote` (version `1.0.35`) inside Mesa’s subprojects/packagefiles flow.
- Produces a native Rust static library target named `quote`.

**Important symbols / configuration**
- `project('quote', 'rust', version: '1.0.35', license: 'MIT OR Apache-2.0', meson_version: '>= 1.7.0')`
- `rc = meson.get_compiler('rust')` with enforced minimum compiler:
  - hard error if `rustc < 1.31`.
- `rust_args` enables crate features at compile time:
  - `feature="default"`
  - `feature="proc-macro"`
- Compatibility flag for older compilers:
  - adds `--cfg needs_invalid_span_workaround` when `rustc < 1.53`.
- `static_library('quote', 'src/lib.rs', ...)` options:
  - `override_options`: Rust 2018 edition, warning level 0
  - `rust_abi: 'rust'`
  - `native: true` (built for build machine context).

**Dependencies**
- Explicit link to subproject:
  - `pm2 = subproject('proc-macro2-1-rs').get_variable('lib')`
  - `link_with: pm2`.
- Extra Rust search path workaround:
  - `-L dependency=subprojects/unicode-ident-1-rs`
  - comment cites Meson issue `#11306` (dependency resolution workaround).

**Integration role**
- Acts as one Rust ecosystem node in Mesa’s vendored dependency graph.
- Bridges Meson’s native build orchestration with Rust crate feature gating and cross-crate linkage (`proc-macro2`, `unicode-ident`).

**Risks / maintenance concerns**
- Version-conditional cfg logic may become stale as compiler baselines rise.
- Hardcoded workaround path for `unicode-ident` is brittle if subproject layout changes.
- `warning_level=0` can hide useful diagnostics during dependency updates.
- `native: true` is correct for build-time tooling crates, but can be problematic if reused in target/runtime contexts.

**Study notes**
- If updating this crate, verify:
  - rustc minimum still matches upstream crate policy,
  - whether `needs_invalid_span_workaround` is still required,
  - whether Meson issue workaround can be removed,
  - transitive dependency expectations (`proc-macro2`, `unicode-ident`) remain stable.

