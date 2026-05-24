# Research: sources/graphics/mesa/src/freedreno/ir3/ir3_validate.c

Source group: `group-020935-629ef152464e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/ir3/ir3_spill.c`

**Purpose**
Implements IR3 register-pressure analysis and SSA-form spilling/reloading. It has two modes:
1. `ir3_calc_pressure()` computes max pressure with RA-compatible split/collect behavior.
2. `ir3_spill()` rewrites IR to enforce pressure limits, inserts spill/reload/rematerialization, repairs phi/pcopy effects, then rebuilds liveness/merge sets.

**Important symbols / configuration**
- Core state:
  - `ra_spill_ctx`: pressure counters, spill limits, live interval trees, spill slot allocator, base spill address register, block-local state.
  - `ra_spill_interval`: wraps `ir3_reg_interval` with spill metadata (`next_use_distance`, `needs_reload`, `already_spilled`, `cant_spill`, `can_rematerialize`, `dst` remap).
  - `ra_spill_block_state`: per-block next-use arrays, cycle estimate, remap table, deferred live-out tracking.
- Pressure accounting / eviction:
  - `interval_add/delete/readd`, `limit()`, RB trees (`full_live_intervals`, `half_live_intervals`) ordered by `spill_interval_cmp`.
  - `spill_interval_cmp()` prioritizes rematerializable values, then farther next use.
- Spill/reload machinery:
  - `spill()`, `reload()`, `reload_def()`, `rewrite_src_interval()`, `get_spill_slot()`.
  - `can_rematerialize()`/`rematerialize()` for constant/immediate `MOV`.
  - `add_base_reg()` reserves a persistent zero base register and reduces full-pressure budget.
- CFG/SSA handling:
  - `compute_next_distance()` and `compute_block_next_distance()` approximate use distance with loop-exit bias.
  - Live-in/live-out reconciliation: `spill_live_ins`, `reload_live_ins`, `add_live_in_phis`, `spill_live_outs`, `reload_live_outs`, `update_live_out_phis`.
  - Parallel-copy special path: `handle_pcopy()` (lowers pcopy behavior into spill/reload accounting with temp intervals).
- Post-pass cleanup:
  - `simplify_phi_nodes()`, `cleanup_dead()`, `ir3_create_parallel_copies()`.
  - `fixup_merge_sets()` drops/reconstructs required merges then calls `ir3_merge_regs()`.

**Dependencies**
- Internal IR3 subsystems: liveness, dominance, register intervals/RA hooks, merge-set logic, builder/instruction creation, parallel copy reconstruction.
- Mesa utils: RB tree, hash table, bitsets, `ralloc`.
- Assumes opcode/meta semantics from IR3 (`OPC_META_*`, spill/reload macros, kill flags, merge-set offsets).

**Integration role**
This is the key bridge between IR-level SSA scheduling/RA constraints and hardware register limits. It mutates IR before final RA and ensures resulting pressure fits `limit_pressure`, while preserving semantics across CFG joins/loops/phis and merged interval behavior.

**Risks / edge cases**
- Complex invariants around split/collect/merge sets; incorrect offset/interval propagation can silently corrupt RA assumptions.
- Next-use model is heuristic (`instr_cycles`, hardcoded loop-exit penalty), so spill quality may vary.
- `handle_pcopy()` uses synthetic intervals and non-emitted temporaries; fragile if interval/liveness assumptions change.
- Base register movement via dominance LCA must remain consistent with preamble/early-preamble constraints.
- Heavy IR mutation requires full liveness recompute; stale side data elsewhere would be unsafe.

**Study notes**
Start by tracing `ir3_spill()` end-to-end, then deep-read `handle_block()` (live-in setup → per-instr handling → live-out fixups). After that, focus on `handle_pcopy()` and `fixup_merge_sets()`; they explain most non-obvious correctness work.

---

### `sources/graphics/mesa/src/freedreno/ir3/ir3_validate.c`

**Purpose**
Debug-time IR structural/semantic validator (`ir3_validate`) for freedreno IR3. It aborts on invariant violations to catch compiler bugs early.

**Important symbols / configuration**
- `ir3_validate_ctx`: current block/instruction, seen-def bitset (`defs`) for SSA ordering, cached repeat-instruction set (`rpt_set`).
- Assertion plumbing:
  - `validate_assert` macro and `validate_error()` diagnostic path (`ir3_print_instr`, abort).
- Operand/register checks:
  - `validate_reg()`, `validate_src()`, `validate_dst()`, `reg_class_flags()`.
  - Enforces class compatibility (`half/shared/predicate`), tied-src/dst consistency, alias flag legality, wrmask compatibility, immediate legality.
- SSA and CFG ordering:
  - `validate_def()` ensures unique/in-order serials.
  - `validate_phi()` and `validate_phi_src()` enforce phi placement and predecessor-indexed source validity.
- Instruction semantic checks:
  - `validate_instr()` has opcode-category rules (cat1/3/4/5/6/7), register-size/type coupling, macro-specific arity/class constraints, special handling for s2en/alias/scalar ALU.
- Repeat validation:
  - `validate_rpt()`/`block_contains_rpt()` ensure rpt chains are block-contained and physically present.
- Top-level gate:
  - Disabled under `NDEBUG` (`VALIDATE=0`), so mainly debug/developer safety net.

**Dependencies**
- IR3 core types/helpers/opcode utilities (`ir3.h`, `instr-a3xx.h`, compiler props helpers).
- Mesa utility alloc/set/bitset infrastructure.

**Integration role**
Called as a consistency guard between passes; validates that transformations (spilling, scheduling, lowering, copy/phi rewrites, aliasing) did not violate IR invariants required by later backend stages.

**Risks / edge cases**
- Validator strictness can lag new opcodes/macros/features, causing false positives or missed checks.
- Some rules are architecture-property gated (`has_scalar_predicates`, `has_scalar_alu`, quirks), so mismatched compiler-info wiring can mis-validate.
- Debug-only behavior means release builds won’t catch these failures at runtime.

**Study notes**
For pass authors, `validate_instr()` is the contract checklist. When adding a new opcode form, update cat-specific branches and pcopy/alias/tied/size logic together.

---

### `sources/graphics/mesa/src/freedreno/ir3/meson.build`

**Purpose**
Build definition for the IR3 static library and its IR3 unit tests in freedreno.

**Important symbols / configuration**
- Codegen targets:
  - `ir3_nir_trig_c`, `ir3_nir_imul_c`, `ir3_nir_branch_and_or_not_c`, `ir3_nir_triop_bitwise_c` generated via Python scripts with NIR algebraic deps.
  - Parser/lexer generation: `ir3_parser` (`bison`) and `ir3_lexer` (`flex`).
- Library composition:
  - `libfreedreno_ir3_files` enumerates IR3 backend sources, including `ir3_spill.c` and `ir3_validate.c`.
  - `libfreedreno_ir3 = static_library(...)` with hidden symbols, explicit include dirs, c args, and link/dependency wiring.
- Tests:
  - `ir3_disasm`, `ir3_delay_test` executables registered under suite `freedreno`.

**Dependencies**
- Toolchain-time: `prog_python`, `prog_bison`, `prog_flex`.
- Link/build-time: `libir3encode`, `libfreedreno_common`, `idep_libir3decode`, `idep_nir_headers`, `idep_mesautil`, etc.
- Uses top-level Meson vars (`inc_*`, `ld_args_build_id`, `dir_compiler_nir`, `nir_algebraic_depends`).

**Integration role**
Defines how IR3 compiler sources and generated artifacts are assembled into a reusable static library for freedreno backend and validates key functionality via focused tests.

**Risks / edge cases**
- Generated-source drift if script deps (`nir_algebraic_depends`) are incomplete.
- Bison/flex version differences can break strict flags (`-Werror`, `-Wcounterexamples`).
- `build_by_default : false` means consumers/tests must explicitly request this target path in some build setups.

**Study notes**
When adding a new IR3 pass, update `libfreedreno_ir3_files`; for new generated algebraic lowers, mirror the existing custom-target pattern and dependency wiring.

