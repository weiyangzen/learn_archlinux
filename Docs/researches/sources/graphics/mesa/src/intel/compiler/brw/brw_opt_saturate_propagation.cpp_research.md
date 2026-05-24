# Research: sources/graphics/mesa/src/intel/compiler/brw/brw_opt_saturate_propagation.cpp

Source group: `group-021480-ad7162bf8951`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_bank_conflicts.cpp`
- **Purpose**: Post-regalloc GRF layout permutation pass to reduce ternary instruction bank conflicts by remapping VGRF addresses without changing program semantics.
- **Important symbols/config**:
  - SIMD/scalar abstraction (`vector_type`, `adds/subs/mask/sums`) with SSE2 fast path and scalar fallback.
  - `partitioning`: builds indivisible GRF “atoms” from read/write contiguity constraints.
  - `shader_reg_constraints`: pins unsafe atoms (implicit send regs, `r127` pre-Gfx10 behavior, fixed GRFs, EOT sources).
  - `shader_conflict_weight_matrix`: computes pairwise conflict costs (parity-aware) with loop-weight heuristic.
  - `optimize_reg_permutation`: greedy swap optimization across same-size unconstrained atoms.
  - `bank_of()`: 4-bank mapping (`Lo/Hi x Even/Odd`).
- **Dependencies**: `brw_shader.h`, CFG iteration macros, reg sizing helpers (`regs_read/regs_written`), ISA/device info.
- **Integration role**: Runs after register allocation (`assert(s.grf_used)`), before lowering/final codegen; updates all VGRF src/dst via `transform()`.
- **Risks**:
  - Model is heuristic and partly empirical (explicit FINISHME for Gfx10+ rules; disabled for Gfx20+).
  - `int16_t` saturated cost accumulation may cap benefits in very large shaders.
  - Greedy local swaps may miss global optimum.
- **Study notes**: Start from `brw_opt_bank_conflicts() -> partitioning -> constraints -> conflicts -> optimize -> transform`; verify with `has_bank_conflict()` utility.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_cmod_propagation.cpp`
- **Purpose**: Propagates/removes compare flag-setting instructions by folding conditional modifiers into producers (especially `CMP x,0` and `CMP`-as-subtract to `ADD` patterns).
- **Important symbols/config**:
  - `cmod_propagate_cmp_to_add()`: handles `CMP` vs prior `ADD`, with strict float/integer overflow/NaN/Inf/saturate correctness checks.
  - `comparison_is_same()` / `regs_are_same()`: relaxed equivalence helpers for int type-size-compatible comparisons.
  - `opt_cmod_propagation_local()`: reverse scan per block, tracks flag reads/writes, removes redundant `MOV/CMP/AND` flag ops, or rewrites producer cmod.
- **Dependencies**: EU opcode/type helpers, region overlap checks, flag read/write APIs, device-specific behavior.
- **Integration role**: Local CFG pass; invalidates instruction dependency analysis on progress.
- **Risks**:
  - Correctness is sensitive to signedness, saturation, NaN handling, and integer overflow corner cases.
  - Conservative bailouts may leave opportunities; aggressive changes could break flag semantics.
- **Study notes**: Focus on guard conditions around saturate and floating NaN/Inf tables; these are the critical correctness boundaries.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_cmp_flag_destination.cpp`
- **Purpose**: Reduces false flag dependencies from `CMP/CMPN` by redirecting flag writes to alternate flag subregisters or replacing some compares with non-flag instructions (`ASR` patterns).
- **Important symbols/config**:
  - `opt_cmp_flag_destination_local()`: scans forward to see if current flags are unused before overwrite.
  - Special rewrites:
    - `cmp.l x,0` (signed) -> `asr x, (bits-1)`.
    - `cmp.nz x,0` (int) -> `asr -(abs(x)), (bits-1)` idiom.
  - Flag relocation logic varies by dispatch width/device (`+1`, `+2`, or Xe2 `+4`).
- **Dependencies**: flag read/write introspection, type helpers, shader stage constraints (`sample_mask_flag_subreg`).
- **Integration role**: Scheduling-enabling pass before later flag-sensitive optimizations.
- **Risks**:
  - Must avoid colliding with kill/sample-mask related flag usage.
  - Pattern rewrites are type- and condition-specific; wrong match would alter results.
- **Study notes**: Validate relocation policy across `dispatch_width` and `devinfo->ver >= 20` paths.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_combine_constants.cpp`
- **Purpose**: Post-main-loop pass that promotes selected immediates to GRF loads (`mov(1)`), sharing constants across uses and handling negation-equivalent values.
- **Important symbols/config**:
  - Candidate model: `value` with type interpretation (`float_only`, `integer_only`, `either_type`), negation masks, per-instruction linkage.
  - Greedy combiner: `brw_combine_constants()` / `combine_constants_greedy()` in 3 passes (must-emit non-negatable, must-emit negatable, allow-one-constant pairs).
  - Hardware-aware immediate support: `supports_src_as_imm()`, `can_promote_src_as_imm()` (Gfx-version/opcode-specific constraints).
  - Placement/allocation:
    - Dominator-based insertion point via `idom.intersect`.
    - Slot allocator in temporary VGRFs with alignment (`get_alignment_for_imm`, HF alignment handling).
  - Rewrites users via `reg_link` lists, adjusts types/negations, SEL fixups and operand swapping.
- **Dependencies**: CFG, builder, live/dominator analysis, half-float utils, reg allocation helpers.
- **Integration role**: Lowers immediate pressure and legalizes source constraints late; invalidates instruction+variable analyses.
- **Risks**:
  - Complex type/negation semantics across float/int and size changes.
  - Device-specific immediate legality for MAD/BFN/BFE/CSEL is easy to regress.
  - Register-pressure tradeoff: promoted constants consume VGRF slots.
- **Study notes**: Trace pipeline: collect candidates -> combine -> compute use dominator -> allocate slots -> emit loads -> patch uses.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_copy_propagation.cpp`
- **Purpose**: Implements both classic local/global available-copy propagation and def-use based propagation, including constant propagation.
- **Important symbols/config**:
  - ACP structures (`acp_entry`, `acp` RB trees by src/dst).
  - Dataflow engine `brw_copy_prop_dataflow` with sets: `livein/liveout/copy/kill/undef/reachin/exec_mismatch`.
  - `try_copy_propagate` / `try_constant_propagate_value`: large legality matrix for regioning, source modifiers, EOT constraints, BF16, 3-src rules, instruction-specific immediate placement/commutation.
  - Secondary SSA-def path: `brw_opt_copy_propagation_defs()` using `def_analysis`.
- **Dependencies**: bitsets, RB trees, LUT helpers, live/IP/def analyses, constant folding.
- **Integration role**: Core mid-end simplification pass; feeds later DCE/coalescing/CSE by shrinking copy chains.
- **Risks**:
  - Regioning constraints and type/stride composition are highly hardware-sensitive.
  - Incorrect propagation around EOT payload constraints or execution-mask mismatch can miscompile.
  - Complex opcode-specific immediate legality.
- **Study notes**: Distinguish two modes:
  - ACP + global dataflow (`brw_opt_copy_propagation`).
  - Direct def-based simplification (`brw_opt_copy_propagation_defs`).

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_cse.cpp`
- **Purpose**: SSA-based global common subexpression elimination with hashing + structural equivalence checks.
- **Important symbols/config**:
  - Expression filter: `is_expression()` excludes side-effecting/volatile ops.
  - Local-only barrier policy: `local_only()` for channel-enable-dependent ops and selected opcodes.
  - Matching:
    - `instructions_match()` + per-kind match helpers (SEND/TEX/MEM/DPAS/etc.).
    - `operands_match()` handles commutativity and special float MUL negate-equivalence.
  - Hashing: `hash_inst()` with kind-specific fields and commutative canonicalization.
  - Remap model: `remap_entry` and deferred source remapping/removal.
- **Dependencies**: set/xxhash infra, idom analysis, def analysis.
- **Integration role**: Eliminates redundant SSA computations if dominating equivalent exists and flag semantics allow.
- **Risks**:
  - Missing a semantic field in hash/match causes unsafe merges.
  - Flag-write handling is conservative but crucial.
  - Local-only ops must not cross control-flow mask barriers (HALT handling is explicit).
- **Study notes**: Verify hash/match symmetry for each instruction kind whenever instruction structs evolve.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_dead_code_eliminate.cpp`
- **Purpose**: Dataflow-aware DCE that removes dead writes/instructions and strips unused conditional modifiers.
- **Important symbols/config**:
  - `can_eliminate`, `can_omit_write`, `can_eliminate_conditional_mod`.
  - Reverse block walk with live var and flag liveness (`live_analysis` output).
  - Rewrites dead dst to `null`, converts removable instructions to NOP, then removes NOPs.
- **Dependencies**: live analysis (including flag live sets), CFG traversal.
- **Integration role**: Cleanup pass after transformations; preserves control-flow/side-effecting behavior.
- **Risks**:
  - Late-phase constraint: avoids creating new null-dst 3src instructions.
  - Must preserve side effects, accumulator semantics, and flag dependencies.
- **Study notes**: Track both data liveness and flag liveness; many eliminations hinge on flags.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_fill_spill.cpp`
- **Purpose**: Post-regalloc cleanup to remove redundant spill/fill traffic and replace some fills with MOVs.
- **Important symbols/config**:
  - Range helpers: `scratch_intersects`, `scratch_superset`.
  - `brw_opt_fill_and_spill()` block-local scans:
    - Spill followed by matching fill with no invalidation -> fill becomes MOV/NOP.
    - Earlier spill overwritten by later superset spill before any intersecting fill -> remove earlier spill.
    - Duplicate fills from same offset -> second becomes MOV/NOP when safe.
  - Limits optimizations to manageable register counts (`<= 2 * reg_unit`).
- **Dependencies**: scratch instruction shape (`brw_scratch_inst`), lowering helper for fixed GRF mapping.
- **Integration role**: Between RA and VGRF-to-fixed lowering; directly updates spill/fill statistics.
- **Risks**:
  - Assumptions about spill splitting/transposed fills (explicit FINISHME).
  - Overlap handling in wide SIMD paths is conservative to avoid memcpy-like clobber.
- **Study notes**: Good target for future enhancement around split spill/fill matching and multi-MOV emission.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_register_coalesce.cpp`
- **Purpose**: Eliminates raw MOV/load-payload copies by merging non-interfering VGRFs.
- **Important symbols/config**:
  - Candidate checks: `is_coalesce_candidate()`, `is_nop_mov()`.
  - Interference logic: `can_coalesce_vars()` uses live intervals + instruction scan in intersection.
  - EOT safety: `would_violate_eot_restriction()` prevents payload growth beyond g112-g127 limits.
  - Rewrite:
    - Remove MOVs (or keep as flag-only MOV.cmod when needed).
    - Rename src/dst register numbers+offsets through live range window.
- **Dependencies**: live/IP/def analyses, CFG scans, reg sizing.
- **Integration role**: Late optimization to reduce copy overhead and register pressure before final lowering.
- **Risks**:
  - Coalescing across partial writes/conditional mods can subtly break correctness.
  - EOT payload size constraints are hardware-critical.
- **Study notes**: Key correctness hinge is “registers hold same value over overlap,” not just raw liveness overlap.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_saturate_propagation.cpp`
- **Purpose**: Moves `.sat` from `MOV.sat` into the producing instruction when safe, enabling later MOV elimination/coalescing.
- **Important symbols/config**:
  - `propagate_sat()`: handles negate source cases for `MUL/MAD/ADD` by transforming producer operands.
  - `opt_saturate_propagation_local()`: uses def-use (`def_analysis`) and usage count; rejects when producer writes flags or can’t change type/saturate.
- **Dependencies**: def analysis, opcode capability checks (`can_do_saturate`, `can_change_types`).
- **Integration role**: Local canonicalization pass before coalescing/DCE.
- **Risks**:
  - Incorrect negate rewrite with immediates/types would alter math.
  - Restricted to single-use defs to avoid semantic changes for shared values.
- **Study notes**: The pass is intentionally narrow; most value comes from enabling downstream coalescing.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_txf_combiner.cpp`
- **Purpose**: Combines multiple convergent TXF (`LD`/`LD_LZ`) in a block into one divergent texture fetch plus scalar extraction MOVs.
- **Important symbols/config**:
  - `dest_comps_for_txf()` computes component count from response length.
  - Candidate filters: uniform surface def, immediate coordinate, unpredicated, non-residency, limited coord dimensions.
  - `merge_instructions()`:
    - Builds packed coordinate vector via `VEC`.
    - Emits one wider TXF.
    - Replaces originals with per-lane component extracts.
- **Dependencies**: builder, tex instruction metadata, def analysis, uniformity helpers.
- **Integration role**: Reduces sampler round-trips and register pressure for convergent buffer-like fetch patterns.
- **Risks**:
  - Must preserve source equivalence (surface/LOD/other payload semantics).
  - Lane packing and response-length reduction math must stay consistent across exec widths.
- **Study notes**: Currently immediate-coordinate focused; extending to uniform non-immediate defs is possible with dominance/reach checks.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_opt_virtual_grfs.cpp`
- **Purpose**: Two related passes:
  - Split large VGRFs into smaller pieces where contiguity is unnecessary.
  - Compact/remap unused VGRFs.
- **Important symbols/config**:
  - `brw_opt_split_virtual_grfs()`:
    - Computes per-register split points from multi-reg src/dst usage.
    - Reassigns VGRF IDs/offsets, handles `UNDEF` specially by re-emitting segmented undefs.
  - `brw_opt_compact_virtual_grfs()`:
    - Marks used VGRFs, compacts alloc arrays, patches all instruction references and `delta_xy`.
- **Dependencies**: allocation metadata (`s.alloc.sizes/count`), CFG traversal, builder for UNDEF emission.
- **Integration role**: Reduces live intervals/register pressure and analysis overhead; foundational for later RA/optimizations.
- **Risks**:
  - Incorrect split-point marking can break multi-register semantics.
  - Requires careful offset remapping correctness for all operands.
- **Study notes**: Splitting first calls compacting to avoid dead oversized regs tripping assertions.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_packed_float.c`
- **Purpose**: Converts between IEEE float and Intel packed `VF` 8-bit float-like immediate encoding.
- **Important symbols/config**:
  - `brw_float_to_vf(float)`: encodes sign/exponent/mantissa with strict representability checks; returns `-1` if not representable.
  - `brw_vf_to_float(uint8_t)`: inverse decode; special handling for signed zero encodings.
  - `union fu` bitfield view of IEEE-754 single precision.
- **Dependencies**: `brw_reg.h`; no CFG/IR dependencies.
- **Integration role**: Utility used where packed float immediates are needed/validated.
- **Risks**:
  - Bitfield layout assumptions are compiler/ABI sensitive in theory (common in Mesa but worth noting).
  - Representability constraints are intentionally strict; callers must handle `-1`.
- **Study notes**: Edge cases are `±0` and values that collide with zero encoding (`0.125` check).

