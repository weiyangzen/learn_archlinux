# Research: sources/graphics/mesa/src/etnaviv/common/etna_core_info.h

Source group: `group-020900-b12f0de76bdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/etnaviv/common/.clang-format](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/etnaviv/common/.clang-format)

- **Purpose**: Local formatting policy for `etnaviv/common`, inheriting parent style while overriding a few readability-focused rules.
- **Important configuration**
  - `BasedOnStyle: InheritParentConfig`: defers most policy to repo/global config.
  - `DisableFormat: false`: formatting is explicitly enabled here.
  - `AlignConsecutiveBitFields: Consecutive`: improves visual alignment for adjacent bitfields.
  - `ColumnLimit: 100`: hard wrap target for this subtree.
  - `BreakStringLiterals: false`: avoids auto-splitting string literals.
- **Dependencies**: `clang-format` plus parent config resolution.
- **Integration role**: Keeps style consistent for shared headers/source in this common layer without redefining full style.
- **Risks**
  - Parent config changes can silently alter formatting behavior here.
  - `BreakStringLiterals: false` can permit long literals that challenge readability if not manually managed.
- **Study notes**
  - Compare with top-level `.clang-format` to understand effective final style.
  - Check CI/lint hooks to see whether formatting is enforced or advisory.

## [sources/graphics/mesa/src/etnaviv/common/etna_core_info.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/etnaviv/common/etna_core_info.h)

- **Purpose**: Central capability/identity model for Etnaviv cores (GPU + NPU), with feature-bitset helpers.
- **Important symbols**
  - `enum etna_feature`: exhaustive feature flags; `ETNA_FEATURE_NUM` is the bitset bound/sentinel.
  - `struct etna_core_gpu_info`: shader/pipeline limits (instructions, registers, varyings, pipes, constants, etc.).
  - `struct etna_core_npu_info`: NN/TP core topology and SRAM/buffer characteristics.
  - `struct etna_core_info`: hardware IDs (`model`, `revision`, `product_id`, etc.), `halti` level, nested GPU/NPU info, and `feature` bitset.
  - Inline helpers:
    - `etna_core_has_feature(...)` → `BITSET_TEST`
    - `etna_core_disable_feature(...)` → `BITSET_CLEAR`
    - `etna_core_enable_feature(...)` → `BITSET_SET`
- **Dependencies**
  - Standard headers: `<stdbool.h>`, `<stdint.h>`
  - Mesa utility: `"util/bitset.h"` (`BITSET_DECLARE/TEST/CLEAR/SET`)
- **Integration role**: Acts as shared contract for capability discovery and feature gating across Etnaviv components.
- **Risks**
  - Enum ordering/append behavior matters because features are addressed by index in the bitset.
  - Incorrect population of limits/features can cause wrong code paths or invalid HW assumptions.
  - Mutation helpers are unsynchronized; concurrent writers would need external coordination.
- **Study notes**
  - Trace where `etna_core_info` is populated from kernel/HAL queries.
  - Audit call sites of `etna_core_has_feature` to map feature flags to behavior toggles.
  - Verify how `halti` interacts with explicit feature bits (redundant vs authoritative checks).

## [sources/graphics/mesa/src/etnaviv/common/meson.build](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/etnaviv/common/meson.build)

- **Purpose**: Defines a headers-only Meson dependency for the `etnaviv/common` include surface.
- **Important configuration**
  - `idep_etna_common = declare_dependency(...)`
  - `include_directories`: local `.` plus `inc_src` (source include root from parent scope).
- **Dependencies**: Meson build context providing `inc_src`.
- **Integration role**: Lets other Mesa targets depend on common Etnaviv headers without compiling/linking a separate library.
- **Risks**
  - If `inc_src` is mis-scoped or changed upstream, include resolution can fail.
  - Headers-only dependency means no compile-time object boundary; API drift is caught only when consumers build.
- **Study notes**
  - Find consumers of `idep_etna_common` to understand module boundaries.
  - Confirm whether any future C sources in this directory should stay header-only or become a compiled target.

