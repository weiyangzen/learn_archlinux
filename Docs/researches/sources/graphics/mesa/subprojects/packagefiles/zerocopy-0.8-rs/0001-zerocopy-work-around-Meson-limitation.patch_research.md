# Research: sources/graphics/mesa/subprojects/packagefiles/zerocopy-0.8-rs/0001-zerocopy-work-around-Meson-limitation.patch

Source group: `group-021879-ed2de40fb380`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/subprojects/packagefiles/zerocopy-0.8-rs/0001-zerocopy-work-around-Meson-limitation.patch`

- **Purpose**: Carries a downstream patch for `zerocopy` to avoid a Meson/Rust packaging limitation (explicitly referenced Meson PR `#10030` and issue `#13752` in commit message).
- **Key changes**: Replaces `env!("CARGO_PKG_VERSION")` inside multiple `#[cfg_attr(..., doc = concat!(...))]` attributes with hardcoded `"0.8.13"` URLs.
- **Important symbols/config**:
  - `env!("CARGO_PKG_VERSION")` removed.
  - Hardcoded docs.rs version string appears in derive-doc links for `KnownLayout`, `Immutable`, `TryFromBytes`, `FromZeros`, `FromBytes`, `IntoBytes`, `Unaligned`.
  - All edits are doc-attribute-only; no runtime logic changes.
- **Dependencies/integration**:
  - Depends on crate version alignment with `meson.build` (`version : '0.8.13'`).
  - Exists as Mesa packaging glue under `subprojects/packagefiles`, so it is part of vendored build adaptation, not upstream crate behavior.
- **Risks**:
  - **Version drift risk**: If crate version is bumped, links become stale unless patch is updated.
  - **Patch maintenance debt**: Should be removable once Meson fix lands and Mesa updates build flow.
  - **Silent doc mismatch**: Build may still pass while docs links point to wrong version.
- **Study notes**:
  - On future upgrades, first test removing this patch against newer Meson.
  - If kept, enforce a checklist item: patch version string must match project version.

---

### FILE: `sources/graphics/mesa/subprojects/packagefiles/zerocopy-0.8-rs/meson.build`

- **Purpose**: Defines Meson-native build of vendored Rust crate `zerocopy` v`0.8.13` as a static library for Mesa’s subproject ecosystem.
- **Important symbols/configuration**:
  - `project('zerocopy', 'rust', version : '0.8.13', meson_version : '>= 1.7.0')`.
  - `zerocopy_args = ['--cfg', 'feature="derive"']`: forces `derive` feature via rustc cfg flags.
  - `zerocopy_derive = subproject('zerocopy-derive-0.8-rs').get_variable('lib')`: explicit dependency on derive proc-macro crate packaging.
  - `static_library('zerocopy', 'src/lib.rs', rust_abi : 'rust', override_options : [...], link_with : [zerocopy_derive])`.
  - `dep_zerocopy = declare_dependency(link_with : [lib, zerocopy_derive])`: exported dependency object for consumers.
- **Dependencies/integration role**:
  - Integrates `zerocopy` into Mesa’s Meson dependency graph as a reusable dependency object.
  - Couples build to sibling subproject `zerocopy-derive-0.8-rs`.
  - Rust edition pinned via `rust_std=2021`.
- **Risks**:
  - Forcing `feature="derive"` may diverge from upstream Cargo feature resolution assumptions.
  - `warning_level=0` suppresses warnings, potentially hiding portability or future-breakage signals.
  - Static link shape (`link_with` both libs) can become fragile if upstream crate structure changes.
- **Study notes**:
  - Confirm all Mesa consumers rely on derive-enabled behavior before keeping forced feature.
  - Track Meson Rust feature-handling improvements; this file and the patch are linked maintenance points.

