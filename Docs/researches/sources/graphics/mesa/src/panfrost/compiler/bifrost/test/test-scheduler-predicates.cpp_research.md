# Research: sources/graphics/mesa/src/panfrost/compiler/bifrost/test/test-scheduler-predicates.cpp

Source group: `group-021723-6897afe3821f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/test/meson.build`
- **Purpose:** Defines the `bifrost_tests` gtest executable and registers it in Meson’s `panfrost` test suite.
- **Important symbols/config:** `test(...)`, `executable(...)`, `protocol: 'gtest'`, `gnu_symbol_visibility: 'hidden'`, `cpp_args: [cpp_msvc_compat_args]`.
- **Dependencies:** `idep_gtest`, `idep_nir`, generated opcode/builder/enum headers (`idep_bi_opcodes_h`, `idep_bi_builder_h`, `idep_valhall_enums_h`), links `libpanfrost_compiler`.
- **Integration role:** Entry point wiring for all Bifrost compiler unit tests listed here; controls include paths and linkage to compiler internals.
- **Risks:** Test list is manual; new test files can be missed. Tight coupling to internal generated headers can break if build graph changes.
- **Study notes:** This file is the authoritative manifest for which Bifrost test sources actually execute.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/test/test-constant-fold.cpp`
- **Purpose:** Validates `bi_fold_constant` behavior on foldable/non-foldable Bifrost IR patterns.
- **Important symbols/config:** `constant_fold_pred`, `not_constant_fold_pred`, `EXPECT_FOLD`, `EXPECT_NOT_FOLD`, fixture `ConstantFold`, helper `to_string` for diagnostic printing.
- **Dependencies:** `bi_builder.h`, `bi_test.h`, `compiler.h`, gtest; uses many builder ops (`bi_swz_*`, `bi_mkvec_*`, `bi_lshift_or_i32_to`, etc.).
- **Integration role:** Guards correctness of constant-folding rules used by optimization/lowering passes.
- **Risks:** Fold expectations rely on exact bit patterns and current fold policy (e.g., “unsupported” cases); changes in legal folding scope can cause broad test churn.
- **Study notes:** Good map of what is intentionally foldable vs intentionally rejected (non-constant sources, certain op classes, not-result flag cases).

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/test/test-dual-texture.cpp`
- **Purpose:** Tests `bi_opt_fuse_dual_texture` by comparing transformed shader IR against expected fused/non-fused forms.
- **Important symbols/config:** `CASE`/`NEGCASE` macros build two shaders (`A` actual, `B` expected), run pass, compare with `bit_shader_equal`.
- **Dependencies:** Bifrost builder/compiler APIs, stage constants (`MESA_SHADER_*`), gtest.
- **Integration role:** Verifies pattern-matching for combining paired `texs` operations into `texc_dual` including stage/mode/index constraints.
- **Risks:** Encoded immediate values (`0xF9F00144`, etc.) are magic and fragile if encoding rules evolve. Coverage is focused on specific patterns.
- **Study notes:** Tests both positive fusion and guardrails (wrong stage/mode, out-of-bounds indices, mixed coordinates, mixed precision sizes).

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/test/test-lower-swizzle.cpp`
- **Purpose:** Validates `bi_lower_swizzle` rewrite rules for instructions that cannot directly consume certain swizzle forms.
- **Important symbols/config:** `CASE` via `INSTRUCTION_CASE(..., bi_lower_swizzle)`, fixture prebuilds `x3210` swizzled index.
- **Dependencies:** Bifrost builder/test/compiler headers, gtest.
- **Integration role:** Ensures legalization pass inserts/rewrites swizzle helper instructions correctly before later scheduling/packing.
- **Risks:** Opcode coverage is selective; unsupported/new opcodes with similar constraints may regress unnoticed.
- **Study notes:** Shows nuanced behavior: some ops are rewritten, others explicitly left unchanged; includes modifier interactions (`bi_neg`, shifts, `fclamp` swap case).

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/test/test-message-preload.cpp`
- **Purpose:** Tests `bi_opt_message_preload`, which replaces early message-producing ops with preload-register moves where legal.
- **Important symbols/config:** `preload_moves` helper builds `collect` + inserted `mov` sequence from fixed preload registers; `CASE` allocates `shader->info.bifrost`.
- **Dependencies:** Bifrost builder/compiler, gtest, `bifrost_shader_info`.
- **Integration role:** Validates optimization of varying/var_tex message fetches into preloaded registers, including message-count limits.
- **Risks:** Assumes concrete preload register layout (`idx * 4 + i`) and “max two messages” policy; policy/ABI changes will require synchronized updates.
- **Study notes:** Useful for understanding pass limits and mixed-format handling (`f32` vs `f16`, lod-mode variants).

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/test/test-optimizer.cpp`
- **Purpose:** End-to-end unit coverage for core optimizer sequence (`mod_prop_forward`, `mod_prop_backward`, `dce`) and many algebraic/semantic fusions.
- **Important symbols/config:** local `bi_optimizer` pipeline; `CASE` macro forces nontrivial program with `bi_kaboom` to stabilize DCE behavior; heavy use of clamp/result-type enums.
- **Dependencies:** Bifrost builder/test/compiler APIs, gtest.
- **Integration role:** Regression suite for canonicalization, modifier folding, clamp propagation/composition, compare/discard fusion, var_tex fusion, and conversion peepholes.
- **Risks:** Very coupled to current canonical forms and FP edge-case policy (signed zero/rounding footguns); legitimate optimizer refactors can trigger many expected-form diffs.
- **Study notes:** This is the richest behavioral spec for what optimizer transformations are allowed vs explicitly forbidden.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/test/test-pack-formats.cpp`
- **Purpose:** Verifies binary clause packing output from `bi_pack_format` across multiple tuple counts/start offsets.
- **Important symbols/config:** `util_dynarray result`, `bi_packed_tuple` fixtures, `ASSERT_U64_ARRAY_EQUAL` against fixed expected u64 streams.
- **Dependencies:** `compiler.h`, `bi_test.h`, `mesa-gtest-extras.h`, util dynarray APIs, gtest.
- **Integration role:** Golden tests for final emitted bitstream layout logic.
- **Risks:** High brittleness to encoding changes; magic constants are hard to audit and maintain.
- **Study notes:** Cases appear derived from real-world/blob patterns; useful for validating backward-compatible packer behavior.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/test/test-packing.cpp`
- **Purpose:** Unit-tests low-level packing helpers (`bi_pack_literal`, `bi_pack_upper`, `bi_pack_tuple_bits`, `bi_pack_sync`).
- **Important symbols/config:** Subword macros `L/U/T/Z` map to clause subword enums; explicit tuple bit fixtures validate extraction/composition.
- **Dependencies:** `compiler.h`, gtest.
- **Integration role:** Fast, focused correctness checks for primitive pack helpers used by higher-level format packing.
- **Risks:** Tests assume exact bit positions (e.g., shifts from `75 - 64`); small spec shifts can invalidate many constants.
- **Study notes:** Good starting point before reading full `bi_pack_format` behavior in the larger format tests.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/test/test-scheduler-predicates.cpp`
- **Purpose:** Tests scheduler predicate helpers (`bi_can_fma`, `bi_can_add`, `bi_must_message`, `bi_reads_zero`, `bi_reads_temps`, `bi_reads_t`).
- **Important symbols/config:** Fixture allocates builder and temp helper `TMP()`; per-op tests mutate instruction modifiers/clamp to probe predicate changes.
- **Dependencies:** Bifrost builder/test/compiler headers, gtest.
- **Integration role:** Protects legality logic feeding instruction scheduling and pipeline-slot assignment.
- **Risks:** Predicate semantics are subtle and architecture-specific; partial coverage means new edge encodings may bypass tests.
- **Study notes:** Especially informative around same-cycle temporary restrictions and `fadd_v2f16` modifier/clamp encoding constraints.

