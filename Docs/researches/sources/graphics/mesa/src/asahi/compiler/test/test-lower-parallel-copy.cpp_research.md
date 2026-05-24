# Research: sources/graphics/mesa/src/asahi/compiler/test/test-lower-parallel-copy.cpp

Source group: `group-020795-fbf27f9beb80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/asahi/compiler/test/agx_test.h`

- **Purpose:** Shared test harness helpers for AGX compiler unit tests; builds minimal IR contexts/blocks, compares IR structurally, and provides assertion/macros for pass testing.
- **Important symbols/configuration:** `agx_test_builder`, `agx_test_block`, `agx_instr_equal`, `agx_block_equal`, `agx_shader_equal`, `ASSERT_SHADER_EQUAL`, `INSTRUCTION_CASE`.
- **Dependencies:** `agx_builder.h`, `agx_compiler.h`, Mesa util/list/dynarray/ralloc primitives, `agx_print_shader`, gtest failure macro (`ADD_FAILURE`).
- **Integration role:** Foundation layer used by nearly all test files here; standardizes “build input IR -> run pass -> compare expected IR”.
- **Risks:** `agx_instr_equal` does partial raw-`memcmp` with manual pointer-offset skipping; fragile if `agx_instr` layout/padding changes. Equality checks instruction order exactly, so benign reordering in passes will fail tests.
- **Study notes:** Understand this file first; every `CASE` macro in downstream tests depends on its exact semantics.

## `sources/graphics/mesa/src/asahi/compiler/test/test-compact-constants.cpp`

- **Purpose:** Verifies `agx_opt_compact_constants` rewrites encodable FP32 immediates into compact forms and leaves inexact values unchanged.
- **Important symbols/configuration:** `CASE/NEGCASE/CASE32` macros, fixture register `wx`, tests `FP32` and `InexactFP32`.
- **Dependencies:** `agx_builder`, `agx_compiler`, `agx_test` harness, gtest, helper `fui(...)` for float-bit immediates.
- **Integration role:** Guards a targeted optimizer transform that impacts encoding efficiency.
- **Risks:** Narrow coverage (single positive and single negative scalar case); no broader immediate range, non-float, or vector checks.
- **Study notes:** Good minimal spec: exact representability gates the transform.

## `sources/graphics/mesa/src/asahi/compiler/test/test-lower-parallel-copy.cpp`

- **Purpose:** Tests lowering/scheduling of parallel copy sets into legal move/swap sequences, including cycles and memory-register cases.
- **Important symbols/configuration:** Local `CASE` macro around `agx_emit_parallel_copies`; `agx_copy` arrays encode copy graph; tests include `Swap`, `Cycle3`, `TwoSwaps`, `VectorizeAlignedHalfRegs`, `StackCopies`.
- **Dependencies:** AGX builder/compiler APIs (`agx_mov_to`, `agx_swap`, `agx_memory_register`, `agx_uniform`, immediates), gtest, harness assertions.
- **Integration role:** Validates register allocation / copy resolution backend logic where incorrect ordering can clobber values.
- **Risks:** Expectations are sequence-specific; alternative but valid schedules would fail. `#if 0` disabled case hints known/unfinished corner behavior.
- **Study notes:** This file is effectively a behavioral spec for copy-graph lowering heuristics (dependency ordering, cycle breaking, vectorization opportunities, stack handling).

## `sources/graphics/mesa/src/asahi/compiler/test/test-lower-pseudo.cpp`

- **Purpose:** Ensures pseudo-ops are lowered to concrete AGX bit operations by `agx_lower_pseudo`.
- **Important symbols/configuration:** `CASE/NEGCASE`, fixture registers `wx/wy/wz`; tests `Move` and `Not`.
- **Dependencies:** `agx_test.h` (brings compiler/builder transitively), gtest.
- **Integration role:** Protects canonical lowering mappings (`mov` and `not` to `agx_bitop_to` patterns).
- **Risks:** Very small scope; only two pseudo forms tested, no wider pseudo instruction set coverage.
- **Study notes:** Useful as template for adding more pseudo-lowering assertions.

## `sources/graphics/mesa/src/asahi/compiler/test/test-lower-spill.cpp`

- **Purpose:** Verifies `agx_lower_spill` rewrites memory-register moves into explicit stack load/store ops with correct offsets, formats, and masks.
- **Important symbols/configuration:** Custom `CASE` sets `scratch_size_B = 1024` before pass; fixture predefines scalar/vector reg and memory-reg indices (`wx/hy`, `wx4/hy4`, `mw4/mh4`), masks (`scalar`, `vec4`), formats (`i16`, `i32`).
- **Dependencies:** `agx_builder.h`, `agx_compile.h`, `agx_compiler.h`, util macros (`BITFIELD_MASK`), gtest/harness.
- **Integration role:** Critical correctness tests for spill/fill lowering across sizes (16/32/64), vectors, and non-power-of-two vectors (`Vec6` split behavior).
- **Risks:** Offset assumptions are hardcoded in expectations; coupling to current spill slot layout policy. `scratch_size_B` fixed value may hide behavior under tighter scratch limits.
- **Study notes:** Strong coverage of data-layout semantics; key file for understanding spill ABI in this backend.

## `sources/graphics/mesa/src/asahi/compiler/test/test-minifloat.cpp`

- **Purpose:** Tests minifloat encode/decode helpers for representative values, exactness predicate, and full 8-bit roundtrip.
- **Important symbols/configuration:** `agx_minifloat_decode`, `agx_minifloat_encode`, `agx_minifloat_exact`; loop over all `0x100` codes.
- **Dependencies:** `agx_test.h` (for declarations), gtest.
- **Integration role:** Validates numerical helper logic likely used by immediate compaction/encoding paths.
- **Risks:** Uses `EXPECT_EQ` on float constants; safe here due to exact representable values but still sensitive if implementation changes rounding model.
- **Study notes:** The full roundtrip test gives strong invariant coverage despite concise code.

## `sources/graphics/mesa/src/asahi/compiler/test/test-optimizer.cpp`

- **Purpose:** Large regression suite for optimizer behavior (`backward`, `forward`, then `dce`) including fold/fuse/copyprop/conversion/condition optimizations and hazard non-optimizations.
- **Important symbols/configuration:** `agx_optimize_and_dce`, rich `CASE` family (`CASE16/32/64`, `CASE_NO_RETURN`, `NEGCASE`), helper `agx_fmov`, fixture regs for 16/32/64-bit lanes.
- **Dependencies:** AGX builder/compiler passes, harness, gtest; relies on many IR constructors (`icmp/fcmp/ballot/phi/if/select/...`).
- **Integration role:** Primary behavioral contract for optimizer legality and profitability decisions; includes bug-regression tests (comments referencing CTS issue and phi/fsat bug).
- **Risks:** Sequence-exact expected IR can overconstrain benign optimizer evolution. No explicit per-test pass isolation beyond common pipeline, so interactions are implicitly tested and may obscure root cause on failure.
- **Study notes:** Best entry point for optimizer intent; comments around `FsatWithPhi` and `BallotConstant` document subtle correctness hazards.

## `sources/graphics/mesa/src/asahi/compiler/test/test-repair-ssa.cpp`

- **Purpose:** Validates SSA repair pass on invalid/redefined SSA patterns, then reindexing.
- **Important symbols/configuration:** `pass()` calls `agx_repair_ssa` + `agx_reindex_ssa`; `CASE` toggles `repaired` flag to generate pre/post expectations from one code skeleton; helper `agx_phi_2`.
- **Dependencies:** AGX builder/compiler/harness, gtest, CFG block APIs (`agx_block_add_successor`, cursor placement).
- **Integration role:** Ensures broken SSA from transformations can be repaired correctly in local and CFG merge (`IfElse`) scenarios with inserted phis.
- **Risks:** Limited CFG shapes (local + diamond); no loops or critical-edge-heavy cases in this file.
- **Study notes:** Dual-generation pattern (`repaired` boolean) is compact and expressive for SSA repair specs; useful pattern for adding new CFG cases.

