# Research: sources/graphics/mesa/src/intel/compiler/brw/test_lower_scoreboard.cpp

Source group: `group-021483-3c6859702bfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/brw/test_eu_validate.cpp`
- **Purpose:** Parameterized GoogleTest suite that stress-tests Intel EU instruction validator (`brw_validate_instructions`) across many GPU generations (`skl` through `ptl`), covering encoding legality, regioning rules, type rules, mixed-float constraints, DPAS, scalar-register rules, bfloat16 rules, and generation-specific PRM restrictions.
- **Important symbols/configuration:** `validation_test` fixture initializes `intel_device_info`, ISA (`brw_init_isa_info`), and codegen buffer; `validate()` optionally dumps disassembly via `TEST_DEBUG`; helpers `last_inst`, `clear_instructions()`, `g0/acc0/null/zero`; broad use of low-level mutators (`brw_eu_inst_set_*`) to force edge-case encodings.
- **Dependencies:** `gtest`, Intel compiler internals (`brw_eu.h`, `brw_eu_defines.h`, `brw_disasm_info.h`), device lookup (`intel_device_name_to_pci_device_id`, `intel_get_device_info_from_pci_id`), bitset utilities, ralloc.
- **Integration role:** Acts as the regression firewall for EU validation logic and architecture gating; validates that frontend IR/codegen and bitfield encoders cannot emit illegal machine encodings without detection.
- **Risks:** Very broad and architecture-conditional matrix; easy to introduce false positives/negatives when hardware feature flags evolve (`ver`, `verx10`, `has_*`). Some tests rely on precise implicit behavior (accumulator semantics, mixed-float packing/alignment), so small validator policy changes can cascade.
- **Study notes:** Best read by thematic blocks: generic regioning rules, type-encoding validity sets, mixed-float sections, low-power qword restrictions, DPAS family, Xe2/Xe3-specific rules. Track each block’s `if (devinfo.ver...) return;` first to avoid misreading cross-gen expectations.

## `sources/graphics/mesa/src/intel/compiler/brw/test_helpers.cpp`
- **Purpose:** Shared test utilities plus focused tests for VGRF renumbering and shader-structure comparison.
- **Important symbols/configuration:** `brw_shader_to_string()` prints normalized instruction text; `brw_reindex_vgrfs()` remaps VGRF IDs in first-seen order (dst then src), preserves `alloc.sizes`, moves unused VGRFs to the end, invalidates dependency analysis; `EXPECT_SHADERS_MATCH()` normalizes both shaders then `EXPECT_EQ` on textual form.
- **Dependencies:** `test_helpers.h`, `brw_builder.h`, CFG and validation utilities (`brw_calculate_cfg`, `brw_validate`, `brw_print_instructions`), ralloc.
- **Integration role:** Canonical comparison infrastructure for optimization/lowering pass tests where raw VGRF numbering is nondeterministic or allocation-order-dependent.
- **Risks:** Reindexing mutates shaders in place; tests must avoid assuming original numbering after comparison. String-based equality is strict and sensitive to instruction-order differences.
- **Study notes:** The four `ReindexVGRFs*` tests encode intended map behavior clearly (dest-first/source-first/sizes/unused placement); `MatchShadersSameStructureDifferentNumbers` shows why normalization exists.

## `sources/graphics/mesa/src/intel/compiler/brw/test_helpers.h`
- **Purpose:** Header for reusable testing primitives and base fixture for BRW pass tests.
- **Important symbols/configuration:** `EXPECT_PROGRESS[_RESULT]` and `EXPECT_NO_PROGRESS` wrappers enforce pass return value and before/after textual delta; `brw_shader_pass_test` owns compiler/devinfo/memory context, platform setup (`set_gfx_verx10`, `set_gfx_platform`), shader creation (`make_shader`), and synchronized VGRF alloc helpers across shaders.
- **Dependencies:** `gtest`, `brw_shader.h`, `brw_builder.h`, NIR creation, ralloc, C++ containers.
- **Integration role:** Standardizes pass-test lifecycle: construct valid shader, run pass, validate IR pre/post, assert semantic structural expectations.
- **Risks:** Default platform is `verx10=90`; tests that forget to set platform may accidentally encode Gen9 assumptions. `EXPECT_PROGRESS_RESULT` depends on textual print stability.
- **Study notes:** The warning about unspecified argument evaluation order in `EXPECT_SHADERS_MATCH` comments is important when constructing expected IR deterministically.

## `sources/graphics/mesa/src/intel/compiler/brw/test_insert_load_reg.cpp`
- **Purpose:** Verifies `brw_insert_load_reg` pass behavior for inserting/caching `LOAD_REG` around problematic source forms.
- **Important symbols/configuration:** Tests cover baseline insertion, no-op cases (`already_defs`, stride 0/2, scalar), deduplication (`emit_load_reg_once`), execution mask sensitivity (`no_mask`), and unsupported allocation shape (`odd_size`).
- **Dependencies:** `test_helpers.h`, `brw_builder.h`, pass entrypoint `brw_insert_load_reg`.
- **Integration role:** Guards canonicalization pass that prepares IR for hardware/validator-friendly register usage without over-inserting.
- **Risks:** Heuristics depend on stride/scalar/exec-width interpretation; future pass broadening could invalidate “no progress” expectations.
- **Study notes:** Compare `basic` vs `emit_load_reg_once` to understand memoization scope; `no_mask` shows mask state contributes to distinct inserted loads.

## `sources/graphics/mesa/src/intel/compiler/brw/test_lower_regioning.cpp`
- **Purpose:** Tests regioning-lowering transforms, especially tricky BF16-to-F accumulator movement under wide SIMD.
- **Important symbols/configuration:** `bf_to_f_accumulator` sets `dg2`, runs `brw_lower_simd_width` then `brw_lower_regioning`, and expects split group-of-8 sequence with temporary UNDEF/MOV fixups and per-accumulator targeting.
- **Dependencies:** `test_helpers.h`, `brw_builder.h`, passes `brw_lower_simd_width`, `brw_lower_regioning`.
- **Integration role:** Ensures legality-preserving decomposition of regioning patterns that are invalid or unsupported in native wide form.
- **Risks:** Highly architecture- and packing-sensitive; expected IR is exact and may churn when lowering strategy changes while preserving semantics.
- **Study notes:** `sel_ud_d_d` is a useful non-regression control proving pass selectivity; main value is the explicit expected expansion pattern in `bf_to_f_accumulator`.

## `sources/graphics/mesa/src/intel/compiler/brw/test_lower_scoreboard.cpp`
- **Purpose:** Comprehensive correctness suite for `brw_lower_scoreboard`, validating SWSB dependency annotation and inserted syncs over CFG/control-flow and hardware generations.
- **Important symbols/configuration:** `scoreboard_test` defaults to `verx10=120`; helpers `emit_SEND`, `SYNC_NOP`, `SWSB()` parser, `operator==` for `tgl_swsb`; many hazard classes (RAW/WAR/WAW), in-order/out-of-order, loops, if/else joins, EOT SEND behavior differences (`gfx120` vs `gfx200`), pipe inference (`F/I/A/S`), scalar-pipe behavior on Xe3.
- **Dependencies:** `test_helpers.h`, `brw_builder.h`, scheduler metadata (`tgl_swsb`), scoreboard lowering pass.
- **Integration role:** Primary regression net for instruction scheduling barriers/annotations that prevent pipeline hazards on Intel GPUs.
- **Risks:** Expected annotations are tightly coupled to current hazard model; conservative/optimized model tweaks can require broad expected updates. CFG-sensitive tests can be brittle if block formation changes.
- **Study notes:** Start with `parse_swsb`, then RAW/WAR/WAW base cases, then control-flow (`loop*`, `conditional*`), then generation-special tests; this mirrors increasing complexity of dependency resolution.

## `sources/graphics/mesa/src/intel/compiler/brw/test_opt_algebraic.cpp`
- **Purpose:** Tests algebraic simplification/folding pass (`brw_opt_algebraic`) and key safety boundaries.
- **Important symbols/configuration:** Positive folds (`imax_a_a`, `sel_a_a`, constant-fold MAD, saturating MOV constants) and intentional non-folds (`fmax_a_a` denorm behavior, `fmin_sat_a_1` NaN+saturate semantics).
- **Dependencies:** `test_helpers.h`, `brw_builder.h`, optimization pass `brw_opt_algebraic`.
- **Integration role:** Protects both optimization wins and IEEE/PRM-sensitive correctness constraints where seemingly obvious rewrites are illegal.
- **Risks:** Numerical corner cases (NaN, denorm flushing, type-conversion saturation) are easy to break with aggressive folding.
- **Study notes:** The negative tests are the key value here; they document semantic constraints future optimizations must preserve, not just missed opportunities.

