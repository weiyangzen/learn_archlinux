# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_fs_lower_regioning.cpp

Source group: `group-021496-113082799323`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_generator.cpp`
**Purpose**
- Lowers FS IR (`elk_fs_inst`) into final Intel EU machine instructions, including message sends, control flow fixups, texture/scratch ops, derivatives, and final binary emission/compaction/debug dump.

**Important symbols/config/configuration**
- `elk_reg_from_fs_reg()`: central FS-reg to EU-reg translation, with heavy gen-specific regioning/DF rules.
- `patch_halt_jumps()`: patches deferred `HALT` targets and applies legacy mask-stack/AMASK cleanup workarounds.
- Specialized emitters: `generate_send`, `generate_fb_write`, `generate_tex`, `generate_mov_indirect`, `generate_shuffle`, `generate_ddx/ddy`, scratch/pull-constant helpers, etc.
- `generate_code(...)`: main opcode dispatch loop; sets per-inst defaults (exec size, predication, compression, flags), applies workarounds, validates, compacts, logs stats.
- Runtime knobs: `runtime_check_aads_emit`, `debug_flag`, `dispatch_width`; shader-bin hashing via BLAKE3.
- Program output: `add_const_data()`, `get_assembly()` (relocs + final program blob).

**Dependencies**
- EU encode/disasm infrastructure: `elk_eu.h`, `elk_disasm_info.h`.
- FS IR/CFG/types: `elk_fs.h`, `elk_cfg.h`.
- Device/workaround metadata: `intel_device_info`, `intel_debug`.
- Utility helpers: half-float conversion, BLAKE3 hashing.

**Integration role**
- Final backend stage after FS scheduling/allocation/lowering passes.
- Encodes architectural quirks/workarounds directly into emission decisions.
- Produces executable kernel plus compile-time metrics for diagnostics and perf tracking.

**Risks / fragile areas**
- Very high generation/platform branching (`ver`, `verx10`, `platform`) with many subtle PRM/empirical workarounds.
- Regioning and indirect-addressing rules are brittle; wrong stride/type alignment can hang GPU.
- `no_dd_check/no_dd_clear`, predication, and partial-width behavior are hazard-prone.
- HALT/UIP/JIP patching correctness is critical for discard/end-thread correctness.
- Multi-instruction lowering paths must preserve flags/cond-mod/predicate semantics.

**Study notes**
- Read `generate_code()` switch first to map opcode families to helpers.
- Trace register legality path: FS reg shape -> `elk_reg_from_fs_reg()` -> per-op lowering helper.
- Track “legacy vs modern” split points (`ver < 6`, `<7`, `>=8`) for mental model.
- Workaround comments are primary correctness documentation; preserve intent when modifying.

---

### `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_live_variables.cpp`
**Purpose**
- Computes liveness for FS virtual GRFs: per-component intervals internally, merged to whole-VGRF ranges for consumers.

**Important symbols/config**
- `setup_def_use()`: builds block-local `use/def` plus flag use/def from instruction stream.
- `compute_live_variables()`: iterative dataflow fixpoint over CFG; also propagates `defin/defout` to screen uses lacking reaching defs.
- `compute_start_end()`: extends per-var ranges using block livein/liveout.
- Constructor builds var mappings (`var_from_vgrf`, `vgrf_from_var`), allocates bitsets, runs full analysis pipeline.
- `validate()`: checks every VGRF src/dst access lies within computed live ranges.
- Interference checks: `vars_interfere()`, `vgrfs_interfere()`.

**Dependencies**
- FS IR and CFG traversal macros (`elk_fs.h`), public API (`elk_fs_live_variables.h`).
- Bitset utilities (`util/bitset.h` indirectly), allocator utilities (`ralloc`, `linear_context`).
- Device info used for flag read/write interpretation (`flags_read/written`).

**Integration role**
- Feeds register allocation and analyses that need accurate live ranges/interference.
- Ensures component-granularity precision while preserving whole-VGRF external interface.

**Risks**
- Assumptions around “complete definition” (`is_partial_write`, predication) can under/over-approximate liveness if opcode semantics change.
- Flag liveness tracks limited state (`flag_*[1]`), so changes in flag modeling could require expansion.
- Any mismatch between `regs_read/regs_written` and real instruction behavior corrupts ranges/interference.

**Study notes**
- Understand `def/use/livein/liveout/defin/defout` separately; `defin/defout` is a notable extra filter.
- Verify with `validate()` when modifying instruction semantics or region widths.
- Keep in mind interval convention in interference checks (`end <= start` treated non-overlap).

---

### `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_live_variables.h`
**Purpose**
- Declares `elk::fs_live_variables` analysis interface and storage layout.

**Important symbols/config**
- `block_data` bitsets: `def/use/livein/liveout/defin/defout` plus flag variants.
- Public mappings/ranges:
- `var_from_vgrf`, `vgrf_from_var`
- `start/end` (per var/component), `vgrf_start/vgrf_end` (merged)
- Query/helpers: `validate`, `vars_interfere`, `vgrfs_interfere`, `var_from_reg`.
- `dependency_class()` reports invalidation dependencies (instruction identity/data flow/variables).

**Dependencies**
- Analysis framework and FS IR declarations: `elk_ir_analysis.h`, `elk_ir_fs.h`.
- Bitset type definitions: `util/bitset.h`.

**Integration role**
- Shared contract for passes querying liveness/interference and analysis invalidation logic.

**Risks**
- Exposes many internal arrays publicly; callers can misuse/mutate if not disciplined.
- `var_from_reg` assumes valid VGRF + offset alignment (`REG_SIZE` granularity).

**Study notes**
- Treat this as analysis API surface; behavior details live in `.cpp`.
- Dependency flags are key when adding transformations that should invalidate liveness.

---

### `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_lower_pack.cpp`
**Purpose**
- Lowers pseudo pack ops (`PACK`, `PACK_HALF_2x16_SPLIT`) into concrete MOV/F32TO16 sequences.

**Important symbols/config**
- `elk_fs_visitor::lower_pack()` scans CFG and rewrites matching opcodes.
- Emits `emit_undef_for_dst(inst)` before expansion for non-partial writes to keep liveness conservative/correct after split.
- `ELK_FS_OPCODE_PACK`: writes packed components via typed `subscript(dst, type, i)`.
- `ELK_FS_OPCODE_PACK_HALF_2x16_SPLIT`:
- Immediate float sources converted at compile-time via `_mesa_float_to_half`.
- Non-immediate source index 1 uses temp `UD` path to satisfy pre-SKL dword alignment constraints.

**Dependencies**
- IR/builder/cfg: `elk_fs.h`, `elk_cfg.h`, `elk_fs_builder.h`.
- Half-float utility: `util/half_float.h`.

**Integration role**
- Canonical lowering pass before codegen, removing backend-unsupported pseudo ops.

**Risks**
- Alignment workaround path is architecture-sensitive; incorrect temp typing/subscripting can mispack halves.
- Liveness/reg-pressure may regress if UNDEF emission logic diverges from partial-write semantics.

**Study notes**
- Good example of “pseudo-op expansion + liveness hygiene”.
- Check generated instruction count/type behavior when adjusting pack semantics.

---

### `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_lower_regioning.cpp`
**Purpose**
- Legalizes instruction regioning, modifiers, and execution types against Intel EU hardware constraints by rewriting IR.

**Important symbols/config**
- Legality predicates:
- `has_invalid_src_region`, `has_invalid_dst_region`
- `has_invalid_src_modifiers`, `has_invalid_dst_modifiers`
- `has_invalid_exec_type`, `has_invalid_conversion`
- Helper policies:
- `required_dst_byte_stride/offset`, `required_exec_type`, `byte_stride`, `is_byte_raw_mov`.
- Rewriters:
- `lower_src_modifiers`, `lower_dst_modifiers`
- `lower_src_region`, `lower_dst_region`
- `lower_exec_type` (bit-cast/split strategy)
- `lower_instruction()` orchestrates transformations; `elk_fs_visitor::lower_regioning()` applies over CFG and invalidates instruction/variable analyses.

**Dependencies**
- FS IR/CFG/builder: `elk_fs.h`, `elk_cfg.h`, `elk_fs_builder.h`.
- Device capability/workaround queries (`devinfo`, platform/version checks).

**Integration role**
- Critical pre-codegen legalization pass ensuring emitted EU regions/types are encodable and safe across gens.
- Encapsulates multiple hardware errata and special restrictions (CHV/IVB/BDW/SKL+ cases).

**Risks**
- Rewrites may alter flag/predicate/cmod semantics if ordering or copy strategy is wrong.
- Temporary insertion can increase pressure and schedule sensitivity.
- Complex interactions among stride/alignment/type constraints can cause cascading rewrites or subtle regressions.

**Study notes**
- Start from `lower_instruction()` to see pass order; ordering matters (dst mods/region first, then src, then exec type).
- Keep `has_inconsistent_cmod()` in mind when moving conditional-mod behavior across instructions.
- When adding new opcodes, update both legality predicates and rewrite masks consistently.

