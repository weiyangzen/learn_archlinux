# Research: sources/graphics/mesa/src/asahi/compiler/agx_validate_ra.c

Source group: `group-020794-ea5671cc3402`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/asahi/compiler/agx_spill.c`

- Purpose: Implements AGX SSA spilling using Braun/Hack-style next-use distance + Belady eviction per block, then edge coupling to keep CFG/phi semantics valid.
- Important symbols/config:
  - `DIST_INFINITY`, `dist_t`, `struct next_uses`: sparse next-use map (`hash_table_u64`) with saturating distance arithmetic (`dist_sum`).
  - `struct spill_block`: per-block spill state (`W_entry/exit`, `S_entry/exit`, `next_use_in/out`, `cycles`).
  - `struct spill_ctx`: whole-pass state (live register set `W`, spilled set `S`, remat table, node sizes/channels, pressure cap `k`, `spill_base`, `remat_only`).
  - `can_remat`, `remat_to`: rematerialization currently only for `MOV_IMM` / `GET_SR`.
  - `limit()`: eviction policy; prefers remat candidates (with future use) over true scratch spill, then by farthest next use.
  - `global_next_use_distances()`: backward dataflow for block boundary next-use, including phi edge handling.
  - `compute_w_entry`, `compute_s_entry`, `min_algorithm`, `insert_coupling_code`: core pipeline.
  - `agx_spill(ctx, k, remat_only)`: pass entry; reserves extra regs (`k -= 8` or `2`), doubles `ctx->alloc` for memory aliases, repairs SSA, validates, runs DCE.
- Dependencies:
  - Mesa utils: bitset, sparse bitset, hash table, dynarray, qsort, worklist.
  - AGX compiler IR helpers/builders/iterators (`agx_builder`, `agx_compiler`, `agx_opcodes`), plus `agx_repair_ssa`, `agx_validate`, `agx_dce`.
- Integration role:
  - Runs before/around RA lowering pipeline to reduce pressure while preserving SSA-ish correctness via post-pass `agx_repair_ssa`.
  - Cooperates with phi lowering and edge semantics; inserts moves/reloads at block boundaries and around exports.
- Risks:
  - Critical-edge assumption (`agx_edge_to_block` asserts no critical edges).
  - Heuristic choices (`compute_w_entry_loop_header`, phi all-or-nothing spill heuristic) may increase spill traffic on some CFGs.
  - `instr_cycles()` is constant `1`; if latency model evolves, next-use quality may lag.
  - Spill insertion for phi sources notes TODO for redundant spills; can create extra memory traffic.
- Study notes:
  - Read with `agx_liveness.c`, `agx_lower_spill.c`, and `agx_register_allocate.c` to understand full spill-lower-RA contract.
  - Focus on how `W`/`S` sets are computed independently per block then reconciled by coupling code.

## `sources/graphics/mesa/src/asahi/compiler/agx_validate.c`

- Purpose: Debug-only IR validator (`#ifndef NDEBUG`) for structural, SSA, source encoding, special-register, and vector-width consistency invariants.
- Important symbols/config:
  - `agx_validate_block_form()`: enforces instruction ordering in block (else-cf, phi, body, trailing cf/export constraints).
  - `is_stack_valid()`: only `MOV` and `PHI` may carry `.memory`.
  - `agx_validate_sources()`: immediate constraints, phi/collect source size checks, memory-source legality.
  - `agx_validate_defs()`: SSA def-before-use and single-assignment (phi sources handled separately).
  - `agx_write_registers()` / `agx_read_registers()`: opcode-specific register footprint model.
  - `agx_validate_width()`: checks actual channel*size against expected footprint and src element-size coherence.
  - `agx_validate_predecessors()`: loop-header flag consistency and pred/succ graph reciprocity.
  - `agx_validate_sr()`: `GET_SR*` opcode ↔ SR enum compatibility.
  - `agx_validate(ctx, after)`: orchestrator; prints shader and aborts on failure unless `AGX_DBG_NOVALIDATE`.
- Dependencies:
  - `agx_compiler.h`, `agx_opcodes.h`, `agx_debug.h`, Mesa compiler utilities/macros.
- Integration role:
  - Called after transforms (including spill) to catch IR contract violations early; serves as pass-level safety net.
- Risks:
  - Validation depends on accurate opcode footprint modeling; new opcodes/features can create false failures if models lag.
  - Debug-only; release builds skip checks, so latent bugs may survive without CI/debug coverage.
- Study notes:
  - Useful companion when editing opcode semantics or introducing new lowering passes.
  - Width rules in read/write helpers are a key spec for AGX IR operand shape.

## `sources/graphics/mesa/src/asahi/compiler/agx_validate_ra.c`

- Purpose: Debug-only post-RA validator that simulates register file contents and ensures each SSA source reads the expected var+slice at assigned registers.
- Important symbols/config:
  - `struct var_offset`: tracks SSA var and 16-bit lane offset per modeled register slot.
  - `struct regfile`: per-block modeled files over `RA_CLASSES x AGX_NUM_MODELED_REGS`.
  - `validate_src()`: core check that physical register contents match source SSA identity.
  - `validate_block()`: block-by-block simulation:
    - merges predecessor regfiles (intersection; mismatches become undefined),
    - handles normal defs,
    - special-cases lowered split moves (`MOV reg<-reg`, `SWAP`),
    - special handling for register phis/live-range split artifacts.
  - Loop-header nuance: treats single-predecessor “loop_header” blocks as normal blocks.
  - `agx_validate_ra()`: full-pass entry; aborts with shader dump on inconsistency.
- Dependencies:
  - AGX IR/RA metadata in `agx_compiler.h` and opcode enums.
- Integration role:
  - Verifies RA/liverange-split correctness after allocation/lowering, complementary to generic IR validator.
- Risks:
  - Assumes modeled register classes/count and phi edge semantics mirror allocator behavior exactly.
  - Complex phi/split edge cases can be brittle if RA transformations change without validator updates.
- Study notes:
  - Read together with `agx_register_allocate.c` and split/lowering passes to understand expected register state transitions.

## `sources/graphics/mesa/src/asahi/compiler/meson.build`

- Purpose: Build wiring for Asahi AGX compiler static library, generated opcode/builder sources, and optional unit tests.
- Important symbols/config:
  - `libasahi_agx_files`: source list includes spill + both validators (`agx_spill.c`, `agx_validate.c`, `agx_validate_ra.c`).
  - `custom_target`s generate:
    - `agx_nir_algebraic.c` from Python script,
    - `agx_opcodes.h/.c`,
    - `agx_builder.h`.
  - `declare_dependency` exports generated headers.
  - `static_library('asahi_compiler', ...)` with hidden symbols, not default-built, links `libagx2_disasm`.
  - Compiler flags include `-Wno-c2x-extensions`.
  - `with_tests` gate defines `agx_tests` gtest executable; includes spill/SSA/lowering tests.
- Dependencies:
  - NIR (`idep_nir`), Mesa util (`idep_mesautil`), AGX libs/headers, gtest for tests.
- Integration role:
  - Central manifest connecting compiler passes and generated opcode infrastructure into Mesa build graph.
- Risks:
  - Generated-source dependency drift (Python generators vs checked-in users) can break builds.
  - If new pass files are added but not listed, they are silently excluded.
  - Tests are conditional on `with_tests`; coverage may be absent in some build configs.
- Study notes:
  - For pass-level debugging, ensure `with_tests` enabled and inspect `test/test-lower-spill.cpp` + `test/test-repair-ssa.cpp` coupling with spill/validation behavior.

