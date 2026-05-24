# Research: sources/graphics/mesa/src/nouveau/compiler/nak/sm75_instr_latencies.rs

Source group: `group-021662-06d00578f491`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/compiler/nak/sm75_instr_latencies.rs`

- **Purpose**
  - Encodes Turing (SM75) instruction latency/scheduling rules for register hazards.
  - Provides latency tables for `RAW`, `WAW`, `WAR` across `GPR`, `UGPR`, `Pred`, and `UPred`, plus scoreboard requirement classification.

- **Important symbols/configuration**
  - `RegLatencySM75`, `URegLatencySM75`: category enums mapping `Op` variants to latency classes.
  - `pred(has_pred, a, b)`: helper to model predicate-dependent extra delay in some `WAW` cases.
  - `SM75Latency::{needs_scoreboards, raw, war, waw}`: public interface consumed by scheduling.
  - `op_category(...)` functions are central dispatchers from IR opcodes to latency class.

- **Dependencies**
  - Uses `crate::ir::*` for `Op`, `RegFile`, operand accessors, and instruction typing.
  - No external I/O; pure policy/lookup logic.

- **Integration role**
  - Acts as architecture-specific backend policy for the scheduler/hazard resolver.
  - `needs_scoreboards` distinguishes decoupled/redirected ops requiring scoreboard tracking vs fixed-delay handling.

- **Risks**
  - Many `panic!` branches on “illegal” op/category combinations: malformed IR or unsupported op extensions will hard-fail.
  - Several comments indicate incomplete/borrowed behavior (`IMADWide` details, undocumented ops, copied Ampere behavior for `F2FP`), so correctness may drift if IR/op semantics evolve.
  - Large hand-coded tables are error-prone to maintain.

- **Study notes**
  - Read in order: `op_category` -> `read_after_write`/`write_after_write`/`write_after_read` -> predicate variants -> `SM75Latency` wrappers.
  - Compare with SM80 file to spot architectural deltas and shared patterns.


## `sources/graphics/mesa/src/nouveau/compiler/nak/sm80_instr_latencies.rs`

- **Purpose**
  - Encodes Ampere/Ada (SM80+) latency and scoreboard policy, extending SM75 model with newer categories (MMA variants, FP16 split classes, CBU/AGU distinctions, separate predicate models).

- **Important symbols/configuration**
  - `RegLatencySM80`, `PredLatencySM80`, `URegLatencySM80`, `UPredLatencySM80`: four distinct hazard domains.
  - Imports shared `pred(...)` helper from SM75 for predicate-dependent `WAW` terms.
  - `SM80Latency::{needs_scoreboards, raw, war, waw}`: public API parallel to SM75.
  - Notable categories: `MMA_1x_collect`, `MMA_2x_collect`, `DMMA`, `Clmad`, `DecoupledAgu`.

- **Dependencies**
  - `crate::ir::*` plus `crate::sm75_instr_latencies::pred`.
  - Pure classification/table logic.

- **Integration role**
  - Architecture-specific scheduler timing model for SM80/Ada paths.
  - Enables differentiated handling for tensor/matrix pipelines and uniform predicate hazards.

- **Risks**
  - Same hard-fail pattern via `panic!` for unsupported op/category combinations.
  - Inline comments like `//6??`, `//10??`, `//18??` indicate uncertainty in some MMA self-latencies.
  - Subtle branch on `uniform_op` and bindless source detection in UReg classification can misclassify if IR invariants change.

- **Study notes**
  - Start from `needs_scoreboards` to understand which categories are treated as variable-latency.
  - Then trace category mapping for tensor ops (`Hmma`/`Imma`) because that is a major SM80 divergence from SM75.


## `sources/graphics/mesa/src/nouveau/compiler/nak/sph.rs`

- **Purpose**
  - Builds/encodes NVIDIA Shader Program Header (SPH) bitfields for non-compute shader stages.
  - Converts `ShaderInfo` + stage-specific IO metadata into packed header words.

- **Important symbols/configuration**
  - Constants: `SPHV4_SHADER_HEADER_SIZE`, `CURRENT_MAX_SHADER_HEADER_SIZE`.
  - `ShaderType`, `OutputTopology`, `PixelImap`: semantic enums used to drive bitfield encoding.
  - `ShaderProgramHeader` encapsulates `data` and staged setters for specific bit ranges.
  - `encode_header(...)` is the top-level assembler for header generation.

- **Dependencies**
  - Internal IR metadata: `ShaderInfo`, `ShaderIoInfo`, `ShaderStageInfo`, `ShaderModelInfo`.
  - Bit operations via `bitview` traits.
  - Hardware field definitions from `nvidia_headers::classes::cla097::sph::*`.
  - `nak_bindings` (`nak_fs_key`) for fragment-key flags.

- **Integration role**
  - Final codegen/packaging step that emits hardware-consumable shader header metadata.
  - Bridges compiler-side semantic info (sysvals, attr maps, stage flags, memory usage) to exact SPH bit layout.

- **Risks**
  - Heavy use of `assert!` for stage/type/range invariants; invalid metadata will panic.
  - Architecture/version split (`sph_version` based on `sm >= 73`) is hard-coded.
  - Many magic bit ranges and fields; easy to regress when header formats evolve.

- **Study notes**
  - Review helper subset views (`imap_*`, `omap_*`) to understand layout partitions.
  - Then inspect `encode_header` stage match arms (VTG vs Fragment vs stage-specific toggles).


## `sources/graphics/mesa/src/nouveau/compiler/nak/spill_values.rs`

- **Purpose**
  - Implements SSA-based register spilling to satisfy per-register-file pressure limits.
  - Uses next-use liveness heuristics (Braun/Hack-inspired) and CSSA-aware phi/parcopy handling.

- **Important symbols/configuration**
  - `Spill` trait + implementations:
    - `SpillGPR` (`GPR -> Mem`)
    - `SpillUniform` (`UGPR -> GPR`)
    - `SpillPred` (`Pred/UPred -> GPR/UGPR`)
    - `SpillBar` (`Bar -> GPR`)
  - `SpillCache`: tracks spill slots and constant propagation-aware spill/fill shortcuts.
  - `SpillChooser`: picks spill victims by farthest next use, with pinned-value exclusions.
  - `SSAState` (`W`, `S`, `P` sets): resident/spilled/pinned tracking.
  - `Function::spill_values(...)`: public entrypoint, then `repair_ssa()` and `opt_dce()`.

- **Dependencies**
  - IR structures/opcodes, liveness (`NextUseLiveness`, block pressure), const tracking, bitsets/hash maps.
  - Debug instrumentation controlled via `DEBUG`.

- **Integration role**
  - Core backend pass between SSA optimization and final register allocation.
  - Ensures pressure constraints while preserving phi semantics and CFG edge consistency.

- **Risks**
  - Complex control-flow logic (loop headers, phi source/dest rewriting, edge spill/fill insertion) is fragile.
  - Many assumptions guarded by `assert!`/`debug_assert!` (CSSA form, non-critical edges, uniform/non-uniform constraints).
  - Heuristic decisions (loop/header resident set seeding) may affect performance unpredictably.

- **Study notes**
  - Follow the two-phase structure:
    1. per-block instruction rewrite with local `W/S/P` maintenance,
    2. edge reconciliation for phi sources and cross-block spill/fill.
  - Read comments around parallel copies and uniform-register exceptions carefully; they encode key invariants.


## `sources/graphics/mesa/src/nouveau/compiler/nak/ssa_value.rs`

- **Purpose**
  - Defines SSA value/reference primitives and allocator used across NAK IR.
  - Guarantees globally unique SSA indices across register files for compact bitset indexing.

- **Important symbols/configuration**
  - `SSAValue { packed: NonZeroU32 }`: packs `idx` (29 bits) + `RegFile` (top bits).
  - `SSARef`: small-object optimized vector-like reference to 1..16 SSA values.
  - `SSAValueArray<SIZE>` stores component count via sentinel encoding in last slot.
  - `SSAValueAllocator`: sole allocator enforcing unique indices.

- **Dependencies**
  - `crate::ir::{HasRegFile, RegFile}`, `compiler::bitset::IntoBitIndex`.
  - Standard traits (`Deref`, conversions, display/debug formatting).

- **Integration role**
  - Foundational data model for all SSA uses/defs, liveness sets, spill/coalescing algorithms, and printing/debugging.

- **Risks**
  - Packing/count encoding is compact but non-obvious; incorrect direct construction would corrupt invariants (mitigated by private `new` + allocator usage).
  - Assumes at most 16 components in `SSARef`; larger vectors panic/reject.

- **Study notes**
  - Focus on invariants: unique `idx`, register-file packing, and `SSARef` component-count encoding.
  - Tests (`test_ssa_ref_round_trip`, `test_ssa_value_print`) are good minimal behavior anchors.


## `sources/graphics/mesa/src/nouveau/compiler/nak/to_cssa.rs`

- **Purpose**
  - Converts IR to CSSA form so phi-related SSA values do not interfere, enabling correct spilling/allocation.
  - Implements Boissinot-style parallel-copy handling adapted to NAK phi ops.

- **Important symbols/configuration**
  - `CoalesceGraph` with nodes/sets for SSA and phi endpoints.
  - `MergedIter` supports ordered merge walks for dominance/interference checks.
  - Key methods:
    - `sets_interfere(...)` (dominance-aware interference test),
    - `sets_merge(...)`,
    - `phi_set_file(...)`, `ssa_set(...)`.
  - `Function::to_cssa()` inserts `OpParCopy`/`OpCopy` where coalescing is unsafe.

- **Dependencies**
  - IR ops (`PhiDsts`, `PhiSrcs`, `ParCopy`, `Copy`), simple liveness, CFG dominance APIs.
  - Optional debug annotations via `DEBUG`.

- **Integration role**
  - Precondition pass for spill/regalloc pipeline (explicitly referenced by `spill_values` comments).
  - Normalizes phi transfer semantics into copy structure compatible with later pressure management.

- **Risks**
  - Correctness depends on liveness/dominance accuracy and phi modeling assumptions.
  - Misclassification in set interference can cause either unnecessary copies (quality loss) or missing copies (semantic break).

- **Study notes**
  - Read from `to_cssa()` outward: how phi src/dst are rewritten, then how `CoalesceGraph` answers merge safety.
  - The adaptation note in comments explains why NAK keeps phi ops and injects copies selectively instead of removing phi immediately.

